# matsusada_lv_control
松定プレしジョンの直流安定化電源（以下LV）のセットアップまわり

## how to set IP address
LV単体では設定できない
-> PCにつなぐ必要あり

### 手順

1. PCとLVをLANでつなぐ（pingが通るようにする）
1. http://000.000.000.000（LVのIP）にブラウザでアクセスする
1. Lantronixの設定用ページが開くので、"network"タブから値を入れる（ほかのタブの機能は未定義動作なようなので触らない）
1. "apply setting"タブで設定を反映
1. （リモートコントロールする際は最初に必ずRENコマンドを呼ぶ必要あり）

### FAQ

Q. IPアドレス変更できないのにどうやってPCとLVをつなぐの?　\
A. LANポートのボタン押しながら起動するとデフォルトIPアドレスが設定されるのでその値にpingを通す（公式マニュアル参照）

## hot to call LV control command
ポートにTCPでascii文字を送るとコマンドとして解釈される  \
ポート番号は10001で固定

### コマンド書式
"#<デバイス番号> <コマンド> ... \r"　の文字列を送る\
例 "#0 VGET \r"

## how to use python script
スクリプト自体はwip

### 構成
IPアドレスの対応ほかは \
"matsusada_network_config.yaml"に分離　\

実際のコマンド呼び出しはyamlを読んだpythonスクリプトが実行

出力はcliにそのまま