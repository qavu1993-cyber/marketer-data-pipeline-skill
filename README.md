# marketer-data-pipeline: a small data pipeline for marketers who don't code

[Tiếng Việt bên dưới](#tiếng-việt)

**Give it one domain. That is all it needs to start.** This Claude Code skill collects the data,
keeps it in three folders, and tells you what changed. A CSV file is optional, because making one
is work too. You decide what should happen to the data. Claude Code writes and runs
the code, then checks the numbers with you.

I am a marketer, not a developer. This is a simplified version of the weekly check I run on my
blog. My own folders look different, but the idea is the same: keep every export, compare, then check. The full story is on dev.to:
[I'm a nocode marketer. My whole data pipeline is three folders and two scripts](https://dev.to/anhquynhvu/im-a-nocode-marketer-my-whole-data-pipeline-is-three-folders-and-two-scripts-1goo).

## What it does

1. **Starts with a domain and a question**, not a dashboard.
2. **Collects the data**: your pages from the sitemap (status, noindex, response time), and clicks
   and impressions from Search Console if Claude can use your browser.
3. **Keeps the raw data untouched** in a folder with its date.
4. **Cleans the data and prints every rejected row**, so no day disappears quietly.
5. **Compares two windows.** A 28-day total can look fine while the last 4 days are down 90%.
6. **Runs five checks** before you believe a number.
7. **Lists possible causes honestly**: what was checked, and what would prove each one wrong.

## Install

1. Copy the `marketer-data-pipeline` folder into `~/.claude/skills/` (all projects) or into
   `.claude/skills/` of one project.
2. Start a new Claude Code session and type `/marketer-data-pipeline`, or say "set up a data
   pipeline for example.com".

You need Python 3.7 or newer. There is nothing else to install.

## Try it without Claude

```
cd marketer-data-pipeline
cp scripts/*.py example/
cd example
python3 collect.py your-domain.com
```

Run it again on another day and it shows what changed. To see the second half with made-up numbers:

```
python3 clean.py
python3 report.py
```

You should see `change: -90%`.

## Good to know

- **A domain alone can't show your clicks.** They are private, so Claude needs your signed-in Search
  Console in the browser. Without it, you still get the page check.
- Use it on a site you own or manage.
- If you do bring a CSV, the scripts expect `date,clicks,impressions`. Your export will probably have other
  column names. Ask Claude to change `clean.py`, not your raw file.
- Don't put your real exports in a public repo.

## Author

QuynhAnh Vu, Agentic Marketer: https://anhquynhvu.com

Drafted with the help of Claude Code. License: MIT.

---

## Tiếng Việt

Skill này giúp bạn dựng một hệ thống dữ liệu nhỏ bằng Claude Code, và **bạn chỉ cần đưa một
tên miền**. Skill tự lấy dữ liệu, lưu vào ba thư mục, rồi cho bạn biết có gì thay đổi. File CSV là
tuỳ chọn, vì tạo ra file CSV cũng tốn công. Bạn quyết định dữ liệu cần được xử lý thế nào. Claude Code viết
code, chạy code, rồi cùng bạn kiểm tra lại con số.

Mình là người làm marketing, không phải lập trình viên. Đây là bản đơn giản hoá của bước kiểm
tra mình chạy hằng tuần trên blog. Thư mục của mình được chia khác, nhưng cách nghĩ thì giống: giữ
lại mọi lần lấy dữ liệu, so sánh, rồi kiểm tra. Bài viết đầy đủ (tiếng Anh) ở
[dev.to](https://dev.to/anhquynhvu/im-a-nocode-marketer-my-whole-data-pipeline-is-three-folders-and-two-scripts-1goo).

**Skill làm gì:**
1. Bắt đầu từ một tên miền và một câu hỏi, không phải từ dashboard.
2. Tự lấy dữ liệu: các trang trong sitemap (mã trạng thái, noindex, thời gian phản hồi), và số
   click, số hiển thị từ Search Console nếu Claude dùng được trình duyệt của bạn.
3. Giữ nguyên dữ liệu gốc trong thư mục `raw`, đặt tên theo ngày lấy.
4. Làm sạch dữ liệu và in ra mọi dòng bị loại, để không có ngày nào biến mất mà bạn không biết.
5. So sánh hai khung thời gian. Tổng 28 ngày có thể trông vẫn ổn trong khi 4 ngày gần nhất đã
   giảm 90%.
6. Kiểm tra 5 bước trước khi tin một con số.
7. Liệt kê các nguyên nhân có thể, kèm theo những gì đã kiểm tra và điều gì sẽ chứng minh nguyên
   nhân đó là sai.

**Cài đặt:** chép thư mục `marketer-data-pipeline` vào `~/.claude/skills/`, mở phiên Claude Code
mới rồi gõ `/marketer-data-pipeline` kèm tên miền của bạn. Máy cần có Python 3.7 trở lên, không phải cài thêm gì khác.

**Lưu ý:** chỉ có tên miền thì không xem được số click, vì đó là dữ liệu riêng của chủ site. Claude
cần Search Console mà bạn đã đăng nhập sẵn trên trình duyệt. Nếu không có, bạn vẫn nhận được phần
kiểm tra các trang. Chỉ dùng cho site của bạn hoặc site bạn quản lý. Số liệu trong thư mục `example` là số giả. Đừng đưa file dữ liệu thật của bạn lên một
repo công khai.

Tác giả: QuynhAnh Vu, https://anhquynhvu.com
