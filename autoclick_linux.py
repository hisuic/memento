"""Linux / Wayland 用の自動クリック。Python の追加パッケージは不要。"""

import argparse
import math
import shutil
import subprocess
import sys
import time


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("1 以上を指定してください")
    return number


def seconds(value):
    number = float(value)
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("0 以上の有限の秒数を指定してください")
    return number


def main():
    parser = argparse.ArgumentParser(description="現在のマウス位置を自動クリックします")
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--rounds", type=positive_int, help="戦闘回数（1 回につき 3 クリック）")
    modes.add_argument("--clicks", type=positive_int, help="クリック回数")
    parser.add_argument("--interval", type=seconds, help="クリック間隔（秒）。戦闘は 1 秒、連打は 0 秒")
    parser.add_argument("--delay", type=seconds, default=5, help="開始までの秒数（初期値: 5）")
    args = parser.parse_args()

    if not shutil.which("ydotool"):
        print("ydotool がありません。README.md の準備を確認してください。", file=sys.stderr)
        return 1

    count = args.rounds * 3 if args.rounds else args.clicks
    interval = args.interval if args.interval is not None else (1 if args.rounds else 0)
    try:
        print(f"{args.delay} 秒後に開始します。クリックしたい場所にマウスを置いてください。", flush=True)
        time.sleep(args.delay)
        for index in range(count):
            subprocess.run(["ydotool", "click", "0xC0"], check=True)
            if args.rounds and (index + 1) % 3 == 0:
                print(f"戦闘: {(index + 1) // 3}/{args.rounds}", flush=True)
            if index + 1 < count:
                time.sleep(interval)
    except KeyboardInterrupt:
        print("\n停止しました。")
        return 130
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"クリックできませんでした: {error}\nydotoold の起動とソケットの設定を確認してください。", file=sys.stderr)
        return 1
    print("完了しました。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
