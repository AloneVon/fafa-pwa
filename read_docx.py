import sys
try:
    from docx import Document
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx", "-i", "https://pypi.tuna.tsinghua.edu.cn/simple"])
    from docx import Document

def read_docx(file_path, limit=100):
    try:
        doc = Document(file_path)
        print(f"=== Content of {file_path} ===")
        count = 0
        for i, p in enumerate(doc.paragraphs):
            text = p.text.strip()
            if text:
                print(f"[{i}] {text}")
                count += 1
            if count >= limit:
                print("... (truncated)")
                break
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    read_docx(r"d:\finally-pwa\fafa-pwa\论文文档\冯艳芳-响应式PWA教育资源共享平台设计与实现.docx", 200)
    read_docx(r"d:\finally-pwa\fafa-pwa\论文文档\附件3.计算机学院毕业论文模板（20240606）.docx", 100)
    read_docx(r"d:\finally-pwa\fafa-pwa\论文文档\181549412_陈建华_Web前端资源商店设计与实现.docx", 50)
