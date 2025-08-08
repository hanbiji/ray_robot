import time
import os
from smart_assistant.speech_recognition.recognizer import listen_and_recognize
from smart_assistant.ai_model.chatbot import get_ai_response
from smart_assistant.text_to_speech.speaker import speak
from smart_assistant.camera.capture import capture_image

def main():
    """
    智能助手的主函数。
    """
    # 定义唤醒词
    WAKE_WORD = "小助手"
    print(f"智能助手已启动。请说 '{WAKE_WORD}' 来唤醒我。")

    # 在测试模式下，为了能完整地测试逻辑，我们限制循环次数
    test_mode = os.getenv("HEADLESS_TESTING") == "1"
    max_loops = 6 if test_mode else float('inf')
    loop_count = 0

    while loop_count < max_loops:
        print(f"\n--- 主循环第 {loop_count + 1} 次 ---")
        # 1. 监听唤醒词
        text = listen_and_recognize()

        if text and WAKE_WORD in text:
            speak("我在，有什么可以帮您？")

            # 2. 监听具体指令
            command = listen_and_recognize()

            if command:
                # 3. 分析并执行指令
                if "拍照" in command:
                    speak("好的，准备拍照。")
                    if capture_image():
                        speak("照片已经拍好了。")
                    else:
                        speak("抱歉，拍照失败了。")

                elif "再见" in command or "退出" in command:
                    speak("好的，再见！")
                    break # 退出主循环

                else:
                    # 作为普通问题，交给 AI 处理
                    speak("好的，让我想一想...")
                    ai_response = get_ai_response(command)
                    speak(ai_response)
            else:
                speak("我没有听到您的指令。")
        elif text == "无操作":
            # 在测试模式下，当模拟指令用完时，会返回这个
            print("测试序列结束，退出程序。")
            break

        # 短暂休眠，避免 CPU 占用过高
        time.sleep(0.5)
        loop_count += 1

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n程序被用户中断。正在退出...")
    finally:
        print("智能助手已关闭。")
