import os
import subprocess
import pyttsx3
from gtts import gTTS, gTTSError

def _speak_with_gtts(text: str, lang: str = 'zh-CN'):
    """
    使用 gTTS (Google Text-to-Speech) 将文本转换为语音并播放。
    需要网络连接和 mpg123 播放器。
    """
    print("正在使用 gTTS 生成语音...")
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        audio_file = "response.mp3"
        tts.save(audio_file)
        print("正在播放语音...")
        subprocess.run(["mpg123", "-q", audio_file], check=True)
        os.remove(audio_file)
        print("播放完成。")
        return True
    except gTTSError as e:
        print(f"gTTS 错误: {e}. 可能是网络问题或语言不受支持。")
        return False
    except FileNotFoundError:
        print("错误: 'mpg123' 未找到。请确保已安装 mpg123 (sudo apt-get install mpg123)。")
        return False
    except Exception as e:
        print(f"使用 gTTS 播放语音时发生未知错误: {e}")
        return False

def _speak_with_pyttsx3(text: str):
    """
    使用 pyttsx3 进行离线语音合成。
    """
    print("正在使用 pyttsx3 (离线) 生成语音...")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        engine.say(text)
        engine.runAndWait()
        print("播放完成。")
        return True
    except Exception as e:
        print(f"使用 pyttsx3 播放语音时发生未知错误: {e}")
        return False

def speak(text: str):
    """
    将文本转换为语音并播放。
    在 HEADLESS_TESTING 模式下，仅打印文本。
    否则，优先尝试 gTTS，如果失败则回退到 pyttsx3。
    """
    if not text:
        print("没有可供朗读的文本。")
        return

    if os.getenv("HEADLESS_TESTING") == "1":
        print(f"[测试模式] 模拟朗读: '{text}'")
        return

    if not _speak_with_gtts(text):
        print("gTTS 失败，尝试使用离线引擎 pyttsx3...")
        _speak_with_pyttsx3(text)

if __name__ == '__main__':
    # 用于直接测试此模块
    print("--- 语音合成模块测试 ---")

    test_text_online = "你好，这是一个在线语音合成测试。"
    print(f"\n测试 gTTS (在线): \"{test_text_online}\"")
    speak(test_text_online)

    print("-" * 20)

    test_text_offline = "如果在线合成失败，这将是一个离线测试。"
    print(f"\n测试 pyttsx3 (离线回退，模拟 gTTS 失败):")
    # 直接调用内部函数来测试回退机制
    _speak_with_pyttsx3(test_text_offline)
