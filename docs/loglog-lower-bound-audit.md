# Historical log-log lower-bound audit

This file belonged to the Bliss-backed pointline-subspace-signature branch and is retained as historical research context. Its statements about the complete algorithm must not be read as the final complexity result for branch pointline-tight-bound.

The tight-bound branch disables the unbudgeted Bliss call and uses exhaustive linear-map transport as the exact fallback. For that specified algorithm, a matching upper and lower bound has now been proved:
\[
\boxed{W(n)=2^{\Theta((\log n)^2)}=n^{\Theta(\log n)}.}
\]
See [tight-worst-case-bound.md](tight-worst-case-bound.md) for the complete proof, including the explicit lower-bound family and the lift to the outer Graph/Compare driver.

The earlier \(n^{\Omega(\log\log n)}\) signature-budget argument is weaker than this new lower bound. The stronger lower bound is obtained because the signature search first exhausts its explicit budget and the active GL fallback then visits all \(2^{k^2+O(1)}\) ordered bases. The theorem is about the specified algorithm, not GI problem complexity. If Bliss is re-enabled as an unbudgeted exact fallback, or if the GL enumeration is replaced by a group-compressed transporter, this tight-bound proof no longer applies and the modified algorithm requires a new analysis.
