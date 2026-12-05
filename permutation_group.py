"""Exact deterministic operations on permutations written as tuples of images."""

from collections import deque
from math import prod


def compose(g, h):
    return tuple(g[u] for u in h)


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return tuple(result)


def add_generator(slots, candidate):
    """Keep the generated group in at most degree squared slots."""
    for i in range(len(candidate)):
        v = candidate[i]
        if v == i:
            continue
        key = i, v
        if key not in slots:
            slots[key] = candidate, inverse(candidate)
            return
        candidate = compose(slots[key][1], candidate)


def generators_compact(generators):
    slots = {}
    for generator in generators:
        add_generator(slots, generator)
    return tuple(forward for forward, _ in slots.values())


def orbit_transversal(degree, generators, point):
    """Return a map from each orbit point to one mover and its inverse."""
    identity = tuple(range(degree))
    found = {point: (identity, identity)}
    queue = deque([point])
    while queue:
        u = queue.popleft()
        path = found[u][0]
        for generator in generators:
            v = generator[u]
            if v not in found:
                mover = compose(generator, path)
                found[v] = mover, inverse(mover)
                queue.append(v)
    return found


class StabilizerChain:
    """Construct a strong generating set by deterministic Schreier closure."""

    def __init__(self, degree, generators, base=None):
        self.degree = degree
        self.identity = tuple(range(degree))
        self.base = self.identity if base is None else tuple(base)
        if tuple(sorted(self.base)) != self.identity:
            raise ValueError("the base must order all positions")
        generators = tuple(map(tuple, generators))
        if any(tuple(sorted(generator)) != self.identity for generator in generators):
            raise ValueError("expected permutations of the given domain")

        self._strong = [(self._first_moved(g), g) for g in generators_compact(generators)]
        while True:
            levels = [tuple(g for start, g in self._strong if start >= i) for i in range(degree)]
            self.transversals = tuple(orbit_transversal(degree, group, u)
                                      for group, u in zip(levels, self.base))
            missing = self._missing_generator(levels)
            if missing is None:
                break
            self._strong.append((self._first_moved(missing), missing))

    def _first_moved(self, g):
        return next(i for i, u in enumerate(self.base) if g[u] != u)

    def _sift(self, g, start):
        for i in range(start, self.degree):
            u = self.base[i]
            at = self.transversals[i].get(g[u])
            if at is None:
                return g
            g = compose(at[1], g)
        return g

    def _missing_generator(self, levels):
        for i, (generators, transversal) in enumerate(zip(levels, self.transversals)):
            for u, (mover, _) in transversal.items():
                for g in generators:
                    residue = compose(transversal[g[u]][1], compose(g, mover))
                    residue = self._sift(residue, i + 1)
                    if residue != self.identity:
                        return residue
        return None

    @property
    def order(self):
        return prod(map(len, self.transversals))

    def contains(self, g):
        g = tuple(g)
        return tuple(sorted(g)) == self.identity and self._sift(g, 0) == self.identity

    def stabilizer_generators(self, prefix):
        """Strong generators fixing the first prefix positions of the base."""
        return tuple(g for i, g in self._strong if i >= prefix)


class InducedAction:
    """Keep a physical permutation group together with a given image action."""

    def __init__(self, degree, generators, image_degree, images):
        generators = tuple(map(tuple, generators))
        self.image_generators = tuple(map(tuple, images))
        if len(generators) != len(self.image_generators):
            raise ValueError("each generator requires one image")
        if any(len(g) != degree for g in generators) or any(
                len(g) != image_degree for g in self.image_generators):
            raise ValueError("generator lengths differ from the declared action degrees")

        self.degree, self.image_degree = degree, image_degree
        glued = [q + tuple(image_degree + v for v in g)
                 for g, q in zip(generators, self.image_generators)]
        self._chain = StabilizerChain(image_degree + degree, glued)

    @classmethod
    def on_subset(cls, degree, generators, positions):
        generators = tuple(generators)
        positions = tuple(positions)
        lookup = {u: i for i, u in enumerate(positions)}
        if len(lookup) != len(positions) or any(not 0 <= u < degree for u in positions):
            raise ValueError("expected distinct positions in the physical domain")
        try:
            images = [tuple(lookup[g[u]] for u in positions) for g in generators]
        except KeyError as error:
            raise ValueError("the subset must be invariant") from error
        return cls(degree, generators, len(positions), images)

    def _physical_part(self, g):
        m = self.image_degree
        return tuple(v - m for v in g[m:])

    def lift(self, image):
        """Find a physical lift of a given permutation in the image."""
        m = self.image_degree
        rest = tuple(image)
        if tuple(sorted(rest)) != tuple(range(m)):
            raise ValueError("expected a permutation of the image domain")
        result = self._chain.identity
        for i in range(m):
            at = self._chain.transversals[i].get(rest[i])
            if at is None:
                return None
            mover, undo = at
            result = compose(result, mover)
            rest = compose(undo[:m], rest)
        return self._physical_part(result)

    def pullback(self, image_generators):
        """Return generators of the full preimage, including the kernel."""
        kernel = self._chain.stabilizer_generators(self.image_degree)
        result = [self._physical_part(g) for g in kernel]
        for image in image_generators:
            g = self.lift(image)
            if g is None:
                raise ValueError("the requested generator lies outside the image")
            result.append(g)
        return generators_compact(result)
