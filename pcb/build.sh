#!/bin/sh
# 基板を作る: 配置 -> Freeroutingで配線 -> GNDベタ -> DRC -> ガーバー・図・部品表
# 環境変数: KPY(KiCad 10のpython) KCLI(kicad-cli) KICAD_FP(footprintsフォルダ) JAVA_EXE FREEROUTING_JAR PY(numpy,pillow,resvg_py入りのpython) WORK(作業フォルダ)
set -e
B=radio; mkdir -p "$WORK/fab" $B/fab
"$KPY" mkpcb.py $B "$WORK" | tail -2
"$KPY" check.py "$WORK/$B.kicad_pcb" | grep 'OVERLAP\|OFFB\|done'
F="$WORK/$B.kicad_pcb"
"$KCLI" pcb drc -o "$WORK/drc.txt" "$F" >/dev/null || true
grep -E '^\[|Found' "$WORK/drc.txt" | sort | uniq -c
rm -f "$WORK"/fab/*
"$KCLI" pcb export gerbers -o "$WORK/fab" -l F.Cu,B.Cu,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts --subtract-soldermask --check-zones "$F" >/dev/null &
"$KCLI" pcb export drill -o "$WORK/fab/" --format excellon -u mm --generate-map --map-format pdf "$F" >/dev/null &
svg() { "$KCLI" pcb export svg -o "$WORK/${B}_$1.svg" --layers "$2" --mode-single --fit-page-to-board --exclude-drawing-sheet $4 "$3" >/dev/null; }
svg top F.Cu,F.SilkS,Edge.Cuts "$F" & svg bot B.Cu,Edge.Cuts "$F" --mirror & svg asm F.Fab,Edge.Cuts "$F" &
svg wire_top F.Cu,Edge.Cuts "$WORK/${B}_traces.kicad_pcb" & svg wire_bot B.Cu,Edge.Cuts "$WORK/${B}_traces.kicad_pcb" &
wait
cp "$WORK"/fab/* $B/fab/; cp "$F" $B/
"$PY" render.py $B "$WORK" >/dev/null; "$PY" wiring.py $B "$WORK" >/dev/null
mv "$WORK"/${B}_preview.png "$WORK"/${B}_asm.png "$WORK"/${B}_wiring.png $B/
"$PY" bundle.py $B
