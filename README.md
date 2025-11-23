# AutoOtaku

**AutoOtaku** is an AI-powered agent designed to automatically simulate browsing and interacting with videos on Bilibili. It acts like a "smart otaku" by analyzing video cover images and content snapshots using a multimodal large language model (LLM) to perceive and understand content.

## Features

*   **Automated Navigation**: Uses ADB (Android Debug Bridge) to scroll and navigate the Bilibili Android app.
*   **Visual Perception**: Captures screenshots and extracts video cover thumbnails using UI hierarchy analysis.
*   **AI Analysis**: Integrates with Alibaba Cloud's Qwen-VL (Vision Language) model to analyze images.
*   **Content Grading**: Evaluates video covers for "edge" or sensitive content (assigning a "level" from 1-10) and generates descriptive tags.
*   **Data Logging**: Saves analyzed images, annotations, and risk levels to a local dataset for further training or review.
*   **High-Risk Filtering**: Automatically separates high-risk content (Level 7+) for easier inspection.

## Prerequisites

*   **Python 3.8+**
*   **ADB (Android Debug Bridge)**: Must be installed and accessible.
*   **Android Device/Emulator**: Connected via USB or TCP/IP, with the Bilibili app installed.
*   **Alibaba Cloud DashScope API Key**: Required for the Qwen-VL model.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd AutoOtaku
    ```

2.  **Install Python dependencies:**
    (It is recommended to use a virtual environment)
    ```bash
    pip install numpy pillow lxml openai
    ```

3.  **Set up Environment Variables:**
    Set your DashScope API key as an environment variable:
    ```bash
    # Linux/macOS
    export DASHSCOPE_API_KEY="sk-xxx"

    # Windows (PowerShell)
    $env:DASHSCOPE_API_KEY="sk-xxx"
    ```

## Usage

1.  **Connect your Android device:**
    Ensure your device is connected and visible via `adb devices`.

2.  **Run the agent:**
    You can run the main script `Otaku.py`. You may need to specify ADB parameters if they differ from defaults.

    ```bash
    python Otaku.py --mac <device_serial> --host <ip_address> --port <adb_port> --adb_path <path_to_adb>
    ```

    **Arguments:**
    *   `--mac`: Device serial number (default: `1ab4919e`).
    *   `--host`: Device IP address (default: `localhost`).
    *   `--port`: ADB port (default: `16449`).
    *   `--adb_path`: Path to the `adb` executable (default: `D:\安卓工具\platform-tools-latest-windows\platform-tools\adb.exe`).

    *Note: You likely need to update the default `adb_path` in `Otaku.py` or pass it as an argument.*

3.  **Output:**
    *   The script will continuously scroll, capture, and analyze.
    *   **Logs**: Console output shows the detected video titles, bounding boxes, and AI evaluation results.
    *   **Data Storage**:
        *   `data/images/`: Saved cover images.
        *   `data/anno/`: JSON annotations/tags.
        *   `data/label/`: Risk levels.
        *   `high_level_data/`: Copies of images deemed "high risk" (Level >= 7).

## Project Structure

*   `Otaku.py`: Main entry point. Handles the loop of scrolling, capturing, and invoking analysis.
*   `AItools.py`: Contains functions for interacting with the OpenAI-compatible LLM API (`鉴` function) and image processing.
*   `adbtools_win.py`: Wrapper class `Adbtools` for ADB commands (screenshot, swipe, click, XML dump).
*   `imgtools.py`: Helper functions for image cropping and similarity calculation (MSE).
*   `OtakuTools.py`: Tools for parsing XML and extracting bounding boxes for video covers.
*   `play.ipynb`: Jupyter notebook for experimenting and testing code snippets.

## Documentation

All functions and classes are fully documented with docstrings. Refer to the source code for detailed parameter and return value descriptions.
