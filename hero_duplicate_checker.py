import re
import tkinter as tk
from collections import defaultdict
from tkinter import messagebox, ttk


APP_TITLE = "英雄重复检测工具"
HERO_COUNT = 5


def split_columns(line):
    return [part for part in re.split(r"\s+", line.strip()) if part]


def parse_hero_id(hero_text):
    first_value = hero_text.split(",", 1)[0].strip()
    if not first_value or not first_value.isdigit():
        return None
    return first_value


def check_duplicate_heroes(text):
    results = []
    duplicate_count = 0
    error_count = 0
    checked_count = 0

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        if not raw_line.strip():
            continue

        columns = split_columns(raw_line)
        if len(columns) < HERO_COUNT:
            error_count += 1
            results.append(f"第 {line_number} 行：格式错误，至少需要 5 个英雄字段，当前只有 {len(columns)} 列。")
            continue

        if len(columns) == HERO_COUNT:
            team_label = f"第 {line_number} 行"
            hero_fields = columns[:HERO_COUNT]
        else:
            team_label = f"队伍 {columns[0]}"
            hero_fields = columns[1 : HERO_COUNT + 1]

        hero_positions = defaultdict(list)
        invalid_fields = []
        for index, hero_field in enumerate(hero_fields, start=1):
            hero_id = parse_hero_id(hero_field)
            if hero_id is None:
                invalid_fields.append(f"英雄{index}({hero_field})")
            else:
                hero_positions[hero_id].append(f"英雄{index}")

        if invalid_fields:
            error_count += 1
            results.append(f"{team_label}：格式错误，无法解析 {', '.join(invalid_fields)} 的英雄ID。")
            continue

        checked_count += 1
        duplicates = {hero_id: positions for hero_id, positions in hero_positions.items() if len(positions) > 1}
        if not duplicates:
            continue

        duplicate_count += len(duplicates)
        for hero_id, positions in duplicates.items():
            results.append(f"{team_label}：英雄ID {hero_id} 重复，位置：{'、'.join(positions)}。")

    if not text.strip():
        return "请先粘贴需要检查的数据。"

    summary = f"检查完成：有效队伍 {checked_count} 行，重复项 {duplicate_count} 个，格式错误 {error_count} 行。"
    if not results:
        return summary + "\n未发现重复英雄ID。"
    return summary + "\n\n" + "\n".join(results)


class HeroDuplicateChecker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("980x700")
        self.minsize(760, 520)
        self.configure(bg="#f4f6f8")

        self._build_ui()

    def _build_ui(self):
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(3, weight=1)

        title = ttk.Label(self, text=APP_TITLE, font=("Microsoft YaHei UI", 18, "bold"))
        title.grid(row=0, column=0, sticky="w", padx=18, pady=(16, 8))

        input_frame = ttk.LabelFrame(self, text="粘贴数据")
        input_frame.grid(row=1, column=0, sticky="nsew", padx=18, pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)

        self.input_text = tk.Text(input_frame, wrap="none", undo=True, font=("Consolas", 11), height=12)
        self.input_text.grid(row=0, column=0, sticky="nsew")
        input_scroll_y = ttk.Scrollbar(input_frame, orient="vertical", command=self.input_text.yview)
        input_scroll_y.grid(row=0, column=1, sticky="ns")
        input_scroll_x = ttk.Scrollbar(input_frame, orient="horizontal", command=self.input_text.xview)
        input_scroll_x.grid(row=1, column=0, sticky="ew")
        self.input_text.configure(yscrollcommand=input_scroll_y.set, xscrollcommand=input_scroll_x.set)

        button_frame = ttk.Frame(self)
        button_frame.grid(row=2, column=0, sticky="ew", padx=18, pady=(0, 10))
        button_frame.columnconfigure(2, weight=1)

        check_button = ttk.Button(button_frame, text="检查", command=self.run_check)
        check_button.grid(row=0, column=0, padx=(0, 10))
        clear_button = ttk.Button(button_frame, text="清空", command=self.clear_all)
        clear_button.grid(row=0, column=1, padx=(0, 10))

        hint = ttk.Label(button_frame, text="支持：队伍ID + 5个英雄，或直接 5个英雄。只检查每行内部英雄ID是否重复。")
        hint.grid(row=0, column=2, sticky="e")

        result_frame = ttk.LabelFrame(self, text="检查结果")
        result_frame.grid(row=3, column=0, sticky="nsew", padx=18, pady=(0, 18))
        result_frame.columnconfigure(0, weight=1)
        result_frame.rowconfigure(0, weight=1)

        self.result_text = tk.Text(result_frame, wrap="word", font=("Microsoft YaHei UI", 11), height=10, state="disabled")
        self.result_text.grid(row=0, column=0, sticky="nsew")
        result_scroll = ttk.Scrollbar(result_frame, orient="vertical", command=self.result_text.yview)
        result_scroll.grid(row=0, column=1, sticky="ns")
        self.result_text.configure(yscrollcommand=result_scroll.set)

    def run_check(self):
        text = self.input_text.get("1.0", "end-1c")
        result = check_duplicate_heroes(text)
        self.set_result(result)

    def clear_all(self):
        if self.input_text.get("1.0", "end-1c").strip() or self.get_result_text().strip():
            if not messagebox.askyesno(APP_TITLE, "确定要清空输入和结果吗？"):
                return
        self.input_text.delete("1.0", "end")
        self.set_result("")

    def set_result(self, text):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", "end")
        self.result_text.insert("1.0", text)
        self.result_text.configure(state="disabled")

    def get_result_text(self):
        self.result_text.configure(state="normal")
        text = self.result_text.get("1.0", "end-1c")
        self.result_text.configure(state="disabled")
        return text


def main():
    app = HeroDuplicateChecker()
    app.mainloop()


if __name__ == "__main__":
    main()
