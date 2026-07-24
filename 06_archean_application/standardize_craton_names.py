"""使用人工核验的本地映射统一太古代数据中的克拉通名称。"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
import unicodedata
from pathlib import Path
from typing import Any

import pandas as pd


# 中文注释：从项目根目录加载集中路径配置，避免依赖当前工作目录。
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from config.paths import (  # noqa: E402
    ARCHEAN_FINAL_PREDICTIONS_CSV,
    ARCHEAN_STANDARDIZED_CSV,
)


# 中文注释：这里只收录已经明确核验的确定性归并关系。
# 未列出的地理名称保持原值，避免自动推断改变科学数据。
CRATON_NAME_MAP = {
    "abitibi": "Superior Craton",
    "abitibi greenstone belt": "Superior Craton",
    "wawa": "Superior Craton",
    "wawa subprovince": "Superior Craton",
    "uchi": "Superior Craton",
    "uchi subprovince": "Superior Craton",
    "pontiac": "Superior Craton",
    "pontiac subprovince": "Superior Craton",
    "barberton": "Kaapvaal Craton",
    "barberton greenstone belt": "Kaapvaal Craton",
    "isua": "North Atlantic Craton",
    "isua greenstone belt": "North Atlantic Craton",
    "southwest greenland": "North Atlantic Craton",
    "southwestern greenland": "North Atlantic Craton",
    "sw greenland": "North Atlantic Craton",
    "eastern dharwar": "Dharwar Craton",
    "eastern dharwar craton": "Dharwar Craton",
    "western dharwar": "Dharwar Craton",
    "western dharwar craton": "Dharwar Craton",
}


def parse_args() -> argparse.Namespace:
    """解析命令行参数。"""
    parser = argparse.ArgumentParser(
        description="使用本地人工核验映射统一克拉通名称。"
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(ARCHEAN_FINAL_PREDICTIONS_CSV),
        help="包含 Craton 列的输入 CSV。",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(ARCHEAN_STANDARDIZED_CSV),
        help="标准化结果 CSV。",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="只检查并报告替换数量，不写入输出文件。",
    )
    return parser.parse_args()


def normalize_lookup_key(value: str) -> str:
    """生成仅用于字典查询的稳定键。"""
    normalized = unicodedata.normalize("NFKC", value)
    normalized = normalized.replace("–", "-").replace("—", "-")
    return re.sub(r"\s+", " ", normalized).strip().casefold()


def standardize_craton_name(value: Any) -> Any:
    """映射已核验别名；空值和未收录名称保持不变。"""
    if pd.isna(value):
        return value
    original = str(value)
    return CRATON_NAME_MAP.get(normalize_lookup_key(original), value)


def standardize_craton_dataframe(data: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """标准化 Craton 列，并保留原始名称列。"""
    if "Craton" not in data.columns:
        raise ValueError("输入 CSV 缺少必需的 Craton 列。")

    output = data.copy()
    if "Craton_original" not in output.columns:
        craton_position = output.columns.get_loc("Craton")
        output.insert(
            craton_position,
            "Craton_original",
            output["Craton"].to_numpy(copy=True),
        )

    # 中文注释：重复运行时始终以原始列为准，保证处理结果可复现。
    standardized = output["Craton_original"].map(standardize_craton_name)
    changed_count = int(
        (
            standardized.fillna("<NA>").astype(str)
            != output["Craton_original"].fillna("<NA>").astype(str)
        ).sum()
    )
    output["Craton"] = standardized
    return output, changed_count


def save_output(data: pd.DataFrame, output_path: Path) -> None:
    """在目标目录中原子写入 CSV。"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8-sig",
            newline="",
            suffix=".csv",
            dir=output_path.parent,
            delete=False,
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            data.to_csv(temporary_file, index=False)
        os.replace(temporary_path, output_path)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()


def main() -> None:
    """运行离线标准化。"""
    args = parse_args()
    data = pd.read_csv(args.input, low_memory=False)
    output, changed_count = standardize_craton_dataframe(data)

    print(f"输入样品数: {len(data)}")
    print(f"标准化替换数: {changed_count}")
    print(f"标准化后名称数: {output['Craton'].nunique(dropna=False)}")
    if args.check_only:
        print("检查模式：未写入文件。")
        return

    save_output(output, args.output)
    print(f"输出文件: {args.output}")


if __name__ == "__main__":
    main()
