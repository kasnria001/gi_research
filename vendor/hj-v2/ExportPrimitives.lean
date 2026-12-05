import ExportMachine
import Workspace.Proved.SSMembership
import Workspace.Proved.SSGroupOrder
import Workspace.Proved.SSPointwiseStab
import Workspace.Proved.SSConstructiveMembership
import Workspace.Proved.MBlk
import Workspace.Proved.KRef
import Workspace.Proved.JohnFinal
import Workspace.Degree.JohnRFinal

open GI.ExportMachine GI.Impl GI.Lang
open Lean (Json toJson)

private def encode : Expr → Json
  | .var i => .arr #[toJson "var", toJson i]
  | .nat n => .arr #[toJson "nat", toJson n]
  | .arith op a b => .arr #[toJson "arith", toJson (binOpName op), encode a, encode b]
  | .nil => .arr #[toJson "nil"]
  | .snoc a b => .arr #[toJson "snoc", encode a, encode b]
  | .length a => .arr #[toJson "length", encode a]
  | .get a i => .arr #[toJson "get", encode a, encode i]
  | .isNat a => .arr #[toJson "isNat", encode a]
  | .ite c a b => .arr #[toJson "ite", encode c, encode a, encode b]
  | .letE a b => .arr #[toJson "let", encode a, encode b]
  | .call i a => .arr #[toJson "call", toJson i, encode a]
  | .prim i a => .arr #[toJson "prim", toJson i, encode a]

/- The program and entry index are the witnesses supplied to the bridge in each upstream proof. -/
def main (args : List String) : IO Unit := do
  let (ram, names) := match args with
    | "--ram" :: rest => (true, rest)
    | _ => (false, args)
  let (program, entry) ← match names with
    | ["membership"] => pure (ssWrapProgram [ssMemF 51], 52)
    | ["group-order"] => pure (ssWrapProgram ssOrdFuns, 60)
    | ["pointwise-stabilizer"] => pure (ssWrapProgram ssStabFuns, 56)
    | ["constructive-membership"] => pure (ssWrapProgram [ssCmF 51 29 19], 52)
    | ["minimal-blocks"] => pure (mblkProgram, 0)
    | ["refinement-2"] => pure (krefProg 2, 0)
    | ["refinement-64"] => pure (krefProg 64, 0)
    | ["johnson"] => pure (johnProgram, 0)
    | ["johnson-degree"] => pure (GI.Degree.johnRProgram, 0)
    | _ => throw (IO.userError "expected one primitive name")
  let out ← IO.getStdout
  if ram then
    writeProgram out (bridgeProgram program entry)
  else
    unless program.prims.isEmpty do
      throw (IO.userError "the expression export requires an empty primitive table")
    out.putStrLn (toJson entry).compress
    for body in program.funs do
      out.putStrLn (encode body).compress
