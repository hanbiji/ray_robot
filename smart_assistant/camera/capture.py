import time

# 注意: 此模块需要 'picamera' 库，并且只能在真实的树莓派硬件上运行。
# 在我们的开发环境中，此代码无法执行，但已根据官方文档编写。

try:
    from picamera import PiCamera
    from picamera.exc import PiCameraError
    IS_PI_ENVIRONMENT = True
except (ImportError, RuntimeError):
    # 如果 picamera 未安装或在非 Pi 环境中，则创建一个模拟类
    IS_PI_ENVIRONMENT = False

    class PiCamera:
        def __init__(self):
            print("警告: PiCamera 未找到。正在使用模拟摄像头。")
            print("此模块的功能将受限，仅用于保证程序流程不中断。")

        def start_preview(self):
            print("模拟摄像头: 开启预览。")

        def stop_preview(self):
            print("模拟摄像头: 关闭预览。")

        def capture(self, output):
            print(f"模拟摄像头: 捕获图像到 {output}。")
            # 创建一个假的图像文件以供测试
            with open(output, 'w') as f:
                f.write("This is a mock image.")

        def close(self):
            print("模拟摄像头: 关闭。")

    class PiCameraError(Exception):
        pass


def capture_image(filepath: str = "capture.jpg"):
    """
    使用树莓派摄像头捕获一张图片并保存到文件。

    Args:
        filepath (str): 保存图片的文件路径。

    Returns:
        bool: 如果成功捕获则返回 True，否则返回 False。
    """
    print("正在初始化摄像头...")

    # 使用 'with' 语句可以确保摄像头资源被正确释放
    try:
        with PiCamera() as camera:
            print("摄像头已初始化。等待2秒让感光元件稳定...")
            # camera.resolution = (1024, 768) # 可以取消注释来设置分辨率
            camera.start_preview()

            # 预热摄像头
            time.sleep(2)

            print(f"正在拍摄照片，保存至 {filepath}...")
            camera.capture(filepath)

            camera.stop_preview()
            print("照片拍摄成功！")
            return True

    except PiCameraError as e:
        print(f"摄像头错误: {e}")
        print("请确保摄像头已正确连接，并且在 raspi-config 中已启用。")
        return False
    except Exception as e:
        print(f"发生未知错误: {e}")
        return False

if __name__ == '__main__':
    # 用于直接测试此模块
    print("--- 摄像头模块测试 ---")
    if IS_PI_ENVIRONMENT:
        print("检测到树莓派环境。")
        if capture_image():
            print("\n--- 测试成功 ---")
            print("图像已成功捕获。")
        else:
            print("\n--- 测试失败 ---")
            print("未能捕获图像。")
    else:
        print("\n未检测到树莓派环境，将使用模拟摄像头进行测试。")
        if capture_image("mock_capture.jpg"):
            print("\n--- 模拟测试成功 ---")
        else:
            print("\n--- 模拟测试失败 ---")
