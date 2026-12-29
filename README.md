# ACアダプターで動く3石AMラジオ

2SC1815を3個使い、普通のイヤホンで聞くAMラジオです。ノイズの多い**スイッチング式ACアダプター**で動かすことを目標に、電源の入口を設計しました。

- 解説（回路図、配線図、部品表、確認手順）: https://yomei-o.github.io/transistor-am-radio/
- バーアンテナの選び方: https://yomei-o.github.io/transistor-am-radio/antenna.html
- 基板に載る小型アンテナの自作: https://yomei-o.github.io/transistor-am-radio/antenna_mini.html
- 段ボール箱で作るアンテナ: https://yomei-o.github.io/transistor-am-radio/antenna_diy.html
- ずんだもんの原理解説: https://yomei-o.github.io/transistor-am-radio/zunda.html
- 80×50mm基板のデータ: [pcb/radio](pcb/radio)（`radio_seeed_gerber.zip` が製造用）

**設計とシミュレーションの段階です。実機ではまだ確かめていません。** 基板は、ブレッドボードで受信を確かめてから注文してください。

## ノイズ対策

| 電源の対策 | 混信音（音声を100%として、ngspiceの計算） |
|---|---|
| 抵抗とコンデンサだけ | 約79% |
| ＋4.7mHコイル2個（この回路） | 約14% |
| ＋アース線 | 約1.5% |

仮定した条件は `sim/run_sim.py` にあります。

## 作り直し方

```sh
pip install schemdraw matplotlib numpy pillow resvg_py
python sim/run_sim.py <ngspice_con.exe>   # sim/results.json
python draw.py                            # 回路図
python breadboard.py                      # ブレッドボード配線図（回路図との照合つき）
(cd pcb && sh build.sh)                        # pcb/ で実行。KiCad 10 と Freerouting が必要（環境変数は中のコメント）
python build.py                           # docs/index.html
python zunda.py                           # docs/zunda.html
python sim/sim_antenna.py <ngspice_con>   # sim/antenna.json
python antenna.py                         # docs/antenna.html
python antenna_diy.py                     # docs/antenna_diy.html
python antenna_mini.py                    # docs/antenna_mini.html
```

結線の元データは `circuit.py` です。基板とブレッドボードは、これと一致しないとエラーになります。
