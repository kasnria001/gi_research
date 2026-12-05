import Workspace.Statement.Machine
import Lean.Data.Json

/- Encode the procedures of a concrete upstream RAM program, one JSON value per line. -/

namespace GI.ExportMachine

open GI.Machine
open Lean (Json toJson)

def binOpName : BinOp → String
  | .add => "add"
  | .sub => "sub"
  | .mul => "mul"
  | .div => "div"
  | .mod => "mod"
  | .lt => "lt"
  | .eq => "eq"

private def encodeExpr : Expr → Json
  | .const k => .arr #[toJson "const", toJson k]
  | .reg r => .arr #[toJson "reg", toJson r]
  | .load a => .arr #[toJson "load", encodeExpr a]
  | .bin op a b => .arr #[toJson "bin", toJson (binOpName op), encodeExpr a, encodeExpr b]

private def encodeStmt : Stmt → Json
  | .nop => .arr #[toJson "nop"]
  | .assign r e => .arr #[toJson "assign", toJson r, encodeExpr e]
  | .store a e => .arr #[toJson "store", encodeExpr a, encodeExpr e]
  | .seq s t => .arr #[toJson "seq", encodeStmt s, encodeStmt t]
  | .cond e s t => .arr #[toJson "cond", encodeExpr e, encodeStmt s, encodeStmt t]
  | .loop e s => .arr #[toJson "loop", encodeExpr e, encodeStmt s]
  | .call r f args => .arr #[toJson "call", toJson r, toJson f, .arr (args.toArray.map encodeExpr)]
  | .ret e => .arr #[toJson "ret", encodeExpr e]

def writeProgram (out : IO.FS.Stream) (program : Program) : IO Unit := do
  for procedure in program.procs do
    out.putStrLn (encodeStmt procedure).compress

end GI.ExportMachine
