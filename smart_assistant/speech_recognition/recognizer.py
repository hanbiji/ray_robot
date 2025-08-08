import speech_recognition as sr
import os
import time

# 用于在测试模式下模拟语音输入
MOCK_INPUT_SEQUENCE = [
    "小助手",
    "你好，请问今天天气怎么样？",
    "小助手",
    "拍照",
    "小助手",
    "再见",
]
INPUT_INDEX = 0

def listen_and_recognize():
    """
    监听麦克风输入，并将语音转换为文本。
    在 HEADLESS_TESTING 模式下，会模拟语音输入。
    """
    global INPUT_INDEX
    if os.getenv("HEADLESS_TESTING") == "1":
        print("[测试模式] 模拟聆听...")
        time.sleep(1) # 模拟聆听延迟
        if INPUT_INDEX < len(MOCK_INPUT_SEQUENCE):
            mock_text = MOCK_INPUT_SEQUENCE[INPUT_INDEX]
            print(f"[测试模式] 模拟识别结果: '{mock_text}'")
            INPUT_INDEX += 1
            return mock_text
        else:
            print("[测试模式] 模拟输入序列结束。")
            # 返回一个不会触发任何操作的文本，让主程序继续运行
            return "无操作"

    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("正在聆听...")
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source, timeout=5)
            print("正在识别...")
            text = recognizer.recognize_google(audio, language='zh-CN')
            print(f"您说的是: {text}")
            return text
    except sr.WaitTimeoutError:
        print("聆听超时，未检测到语音输入。")
        return None
    except sr.UnknownValueError:
        print("抱歉，无法识别您说的内容。")
        return None
    except sr.RequestError as e:
        print(f"无法从 Google Web Speech API 请求结果; {e}")
        return None
    except OSError as e:
        print(f"无法访问麦克风: {e}。请确保已正确安装并连接了麦克风设备。")
        return None
    except Exception as e:
        print(f"语音识别过程中发生未知错误: {e}")
        return None

if __name__ == '__main__':
    # 用于直接测试此模块
    recognized_text = listen_and_recognize()
    if recognized_text:
        print("\n--- 测试成功 ---")
        print(f"最终识别结果: {recognized_text}")
    else:
        print("\n--- 测试失败 ---")
        print("未能识别任何文本。")
