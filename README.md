# gTTS Factory: Command-Line and Web UI Tool
# gTTS 工廠：命令列與網頁介面工具

A versatile and easy-to-use tool for converting text to speech using Google's Text-to-Speech (gTTS) engine. Access the functionality through a powerful command-line interface (CLI) or a simple, interactive web application.

一個多功能且易於使用的工具，可使用 Google 的文字轉語音 (gTTS) 引擎將文字轉換為語音。您可以透過強大的命令列介面 (CLI) 或簡單的互動式網頁應用程式來使用其功能。

<br>


*(This is a representative image of the Gradio UI you will be running locally)*
*(這是在您本機運行的 Gradio UI 示意圖)*

---

## Features / 功能特色

-   **Dual Interface:** Use it as a CLI for scripting or as a Gradio web app for interactive use.
    -   **雙重介面：** 可作為命令列工具用於腳本編寫，或作為 Gradio 網頁應用程式進行互動式操作。
-   **Extensive Language Support:** Access all languages supported by gTTS.
    -   **廣泛的語言支援：** 支援 gTTS 提供的所有語言。
-   **Simple to Use:** Clean, straightforward commands and a self-explanatory web UI.
    -   **簡單易用：** 簡潔明瞭的指令和直觀的網頁使用者介面。
-   **Lightweight:** Built with minimal and lightweight libraries.
    -   **輕量級：** 使用最少且輕量的函式庫建構。

---

## Repository Structure / 儲存庫結構

```
gtts-factory/
│
├── gtts_tool.py         # The main Python script with CLI and Gradio app logic / 包含 CLI 與 Gradio 應用程式邏輯的主要 Python 腳本
├── requirements.txt     # Project dependencies / 專案依賴項目
├── .gitignore           # Files to be ignored by Git / Git 忽略的檔案
└── README.md            # This file / 本檔案
```

---

## Setup and Installation / 設定與安裝

Follow these steps to get the project running on your local machine.
請依照以下步驟在您的本機電腦上運行此專案。

**1. Clone the Repository / 複製儲存庫**

```bash
git clone https://github.com/digimarketingai/gtts-factory.git
cd gtts-factory
```

**2. Create a Virtual Environment (Recommended) / 建立虛擬環境 (建議)**

It's good practice to create a virtual environment to keep project dependencies isolated.
建立虛擬环境以隔離專案的依賴項目是一個好習慣。

*   On macOS and Linux / 在 macOS 和 Linux 上:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
*   On Windows / 在 Windows 上:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

**3. Install Dependencies / 安裝依賴項目**

Install all the necessary Python libraries from the `requirements.txt` file.
從 `requirements.txt` 檔案安裝所有必要的 Python 函式庫。

```bash
pip install -r requirements.txt
```

You are now ready to use the tool! / 您現在已準備好使用此工具！

---

## Usage Guide / 使用指南

### Method 1: Command-Line Interface (CLI) / 方法一：命令列介面 (CLI)

The CLI is perfect for quick conversions and automation.
CLI 非常適合快速轉換和自動化腳本。

**Basic Usage / 基本用法:**

Provide the text you want to convert. It will be saved as `output.mp3` in English by default.
提供您想轉換的文字。預設將以英文儲存為 `output.mp3`。

```bash
python gtts_tool.py "Hello, world! This is a test."
```

**Specify Language and Output File / 指定語言和輸出檔案:**

Use the `-l` or `--language` flag for language and `-o` or `--output` for the filename.
使用 `-l` 或 `--language` 旗標指定語言，使用 `-o` 或 `--output` 指定檔名。

```bash
python gtts_tool.py "你好世界" -l zh-tw -o hello_world_tw.mp3
```

**List All Available Languages / 列出所有可用語言:**

To see a list of all supported languages and their codes, use the `--list-languages` flag.
若要查看所有支援的語言及其代碼列表，請使用 `--list-languages` 旗標。

```bash
python gtts_tool.py --list-languages
```

**CLI Help / CLI 說明:**

For a full list of commands and options, use the `-h` or `--help` flag.
若需完整的指令和選項列表，請使用 `-h` 或 `--help` 旗標。

```bash
python gtts_tool.py --help
```

### Method 2: Gradio Web Interface / 方法二：Gradio 網頁介面

For a more visual and interactive experience, you can launch the Gradio web app.
若想獲得更視覺化、更具互動性的體驗，您可以啟動 Gradio 網頁應用程式。

**Launch the App / 啟動應用程式:**

Run the script with the `--app` flag.
使用 `--app` 旗標運行腳本。

```bash
python gtts_tool.py --app
```

**Access the UI / 存取介面:**

After running the command, you will see output like this in your terminal:
運行指令後，您將在終端機中看到類似以下的輸出：

```
Running on local URL:  http://127.0.0.1:7860
```

Open this URL (`http://127.0.0.1:7860`) in your web browser to use the application.
在您的網頁瀏覽器中打開此 URL (`http://127.0.0.1:7860`) 即可使用該應用程式。

**How to Use the Web App / 如何使用網頁應用程式:**

1.  **Enter Text:** Type or paste the text you want to convert into the "Text to Speak" box.
    - **輸入文字：** 在「Text to Speak」輸入框中輸入或貼上您想轉換的文字。
2.  **Select Language:** Choose your desired language from the dropdown menu.
    - **選擇語言：** 從下拉式選單中选择您想要的語言。
3.  **Submit:** Click the "Submit" button.
    - **提交：** 點擊「Submit」按鈕。
4.  **Listen and Download:** An audio player will appear with your generated speech. You can listen to it directly or use the three-dot menu on the player to download the MP3 file.
    - **聆聽與下載：** 螢幕上會出現一個音訊播放器，播放您生成的語音。您可以直接聆聽，或使用播放器上的三點選單下載 MP3 檔案。
