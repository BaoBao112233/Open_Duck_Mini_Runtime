#!/usr/bin/env python3
"""Read and print the current positions of all configured servo motors.

This script only performs read operations. It does not enable/disable torque
and does not send goal positions.
"""

from __future__ import annotations

import sys
import traceback

from mini_bdx_runtime.duck_config import DuckConfig
from mini_bdx_runtime.rustypot_position_hwi import HWI


def main() -> int:
    try:
        hwi = HWI(duck_config=DuckConfig())
    except Exception as exc:
        print(f"Không thể kết nối bộ điều khiển servo: {exc}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return 1

    print("Tên servo\tID\tGóc hiện tại (rad)")
    print("-" * 42)
    failed = 0

    for name, servo_id in hwi.joints.items():
        try:
            position = hwi.io.read_present_position([servo_id])[0]
            print(f"{name}\t{servo_id}\t{position:.6f}")
        except Exception as exc:
            failed += 1
            print(f"{name}\t{servo_id}\tLỖI: {exc}")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
