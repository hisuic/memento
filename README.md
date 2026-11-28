# 自動クリック

元の `autobattle.py` / `clicspeed.py` はそのまま残しています。
Linux（Wayland）では、新しい `autoclick_linux.py` を使います。
Python の追加パッケージは不要です。

## 準備

Python 3 と [ydotool](https://github.com/ReimuNotMoe/ydotool)（1.0 以降）をインストールしてください。
Ubuntu / Debian なら:

```sh
sudo apt install ydotool
```

別のターミナルで次を実行し、起動したままにします。
`ydotoold` が見つからない場合は、同名のパッケージもインストールしてください。

```sh
sudo ydotoold --socket-path=/tmp/memento-ydotool.sock --socket-own="$(id -u):$(id -g)" --socket-perm=0600
```

実行するターミナルでは次を設定します。

```sh
export YDOTOOL_SOCKET=/tmp/memento-ydotool.sock
```

## 使い方

10 戦分（30 回）、1 秒間隔でクリック:

```sh
python3 autoclick_linux.py --rounds 10
```

6000 回連打（速度は環境によります）:

```sh
python3 autoclick_linux.py --clicks 6000
```

開始までの 5 秒間に、クリックしたい場所にマウスを置いてください。
実行中も現在のマウス位置をクリックするので、マウスは動かさないでください。
止めるときはターミナルに戻って `Ctrl+C`。

`--delay 10` で開始まで 10 秒、`--interval 0.5` でクリック間隔を 0.5 秒にできます。
