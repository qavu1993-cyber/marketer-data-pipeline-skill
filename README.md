# marketer-data-pipeline: a small data pipeline for marketers who don't code

[Tiếng Việt bên dưới](#tiếng-việt)

This Claude Code skill helps you build a data pipeline with **one question, three folders and two
short Python scripts**. You decide what should happen to the data. Claude Code writes and runs
the code, then checks the numbers with you.

I am a marketer, not a developer. This is the shape of the pipeline I use to watch how people
find my blog. The full story is on dev.to:
[I'm a nocode marketer. My whole data pipeline is three folders and two scripts](https://dev.to/anhquynhvu/im-a-nocode-marketer-my-whole-data-pipeline-is-three-folders-and-two-scripts-1goo).

## What it does

1. **Starts with a question**, not a dashboard.
2. **Keeps the raw export untouched** in a folder with its date.
3. **Cleans the data and prints every rejected row**, so no day disappears quietly.
4. **Compares two windows.** A 28-day total can look fine while the last 4 days are down 90%.
5. **Runs five checks** before you believe a number.
6. **Lists possible causes honestly**: what was checked, and what would prove each one wrong.

## Install

1. Copy the `marketer-data-pipeline` folder into `~/.claude/skills/` (all projects) or into
   `.claude/skills/` of one project.
2. Start a new Claude Code session and type `/marketer-data-pipeline`, or say "set up a data
   pipeline for my Search Console export".

You need Python 3.7 or newer. There is nothing else to install.

## Try it without Claude

```
cd marketer-data-pipeline
cp scripts/*.py example/
cd example
python3 clean.py
python3 report.py
```

You should see `change: -90%`. The example numbers are made up.

## Good to know

- The scripts expect a CSV with `date,clicks,impressions`. Your export will probably have other
  column names. Ask Claude to change `clean.py`, not your raw file.
- Don't put your real exports in a public repo.

## Author

QuynhAnh Vu, Agentic Marketer: https://anhquynhvu.com

Drafted with the help of Claude Code. License: MIT.

---

## Tiếng Việt

Skill này giúp bạn dựng một hệ thống dữ liệu nhỏ bằng Claude Code, chỉ với **một câu hỏi, ba thư
mục và hai script Python ngắn**. Bạn quyết định dữ liệu cần được xử lý thế nào. Claude Code viết
code, chạy code, rồi cùng bạn kiểm tra lại con số.

Mình là người làm marketing, không phải lập trình viên. Đây chính là khung mình đang dùng để theo
dõi xem người đọc tìm thấy blog của mình bằng cách nào. Bài viết đầy đủ (tiếng Anh) ở
[dev.to](https://dev.to/anhquynhvu/im-a-nocode-marketer-my-whole-data-pipeline-is-three-folders-and-two-scripts-1goo).

**Skill làm gì:**
1. Bắt đầu từ một câu hỏi, không phải từ dashboard.
2. Giữ nguyên file gốc trong thư mục `raw`, đặt tên theo ngày tải về.
3. Làm sạch dữ liệu và in ra mọi dòng bị loại, để không có ngày nào biến mất mà bạn không biết.
4. So sánh hai khung thời gian. Tổng 28 ngày có thể trông vẫn ổn trong khi 4 ngày gần nhất đã
   giảm 90%.
5. Kiểm tra 5 bước trước khi tin một con số.
6. Liệt kê các nguyên nhân có thể, kèm theo những gì đã kiểm tra và điều gì sẽ chứng minh nguyên
   nhân đó là sai.

**Cài đặt:** chép thư mục `marketer-data-pipeline` vào `~/.claude/skills/`, mở phiên Claude Code
mới rồi gõ `/marketer-data-pipeline`. Máy cần có Python 3.7 trở lên, không phải cài thêm gì khác.

**Lưu ý:** số liệu trong thư mục `example` là số giả. Đừng đưa file dữ liệu thật của bạn lên một
repo công khai.

Tác giả: QuynhAnh Vu, https://anhquynhvu.com
