import subprocess
import time
#from PIL import Image
import PIL.Image
#from io import BytesIO


class Adbtools:
    """
    A tool class for interacting with Android devices via ADB (Android Debug Bridge).

    This class provides methods to execute ADB commands, simulate touch inputs,
    capture screenshots, and manage device state.
    """
    def __init__(self, adb_path, device_ip, port=5555, mac = None):
        """
        Initializes the Adbtools instance.

        Args:
            adb_path (str): The full path to the ADB executable (e.g., '/usr/bin/adb' or 'adb.exe').
            device_ip (str): The IP address of the device. Use 'localhost' for USB connections.
            port (int, optional): The ADB port to connect to. Defaults to 5555.
            mac (str, optional): The device identifier (serial number or MAC-like ID) for USB connections. Defaults to None.
        """
        self.adb_path = adb_path
        self.device_ip = device_ip
        self.mac = mac
        self.port = port
        self.screen_width = 1080
        self.screen_height = 1920
        self.dpi = 180
        self.device = None  # Initialize self.device as None

        # 连接到设备
        #print(self.connect_device())

        print(f"设备分辨率: {self.screen_width}x{self.screen_height}")

    def run_adb_command(self, command):
        """
        Executes an ADB command and returns the text output.

        Args:
            command (list[str]): A list of command arguments to append to the adb command.

        Returns:
            str: The standard output of the executed command. Returns None if execution fails.
        """
        try:
            if self.device_ip == 'localhost':
                result = subprocess.run(
                    [self.adb_path, '-s' , f'{self.mac}' ] + command,
                    capture_output=True,
                    text=True,
                    check=True
                )
            else:
                result = subprocess.run(
                    [self.adb_path, '-s', f'{self.device_ip}:{self.port}'] + command,
                    capture_output=True,
                    text=True,
                    check=True
                )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"ADB 命令执行失败: {e}")
            return None

    def run_adb_command_bin(self, command):
        """
        Executes an ADB command and returns the binary output.

        Args:
            command (list[str]): A list of command arguments to append to the adb command.

        Returns:
            bytes: The standard output of the executed command as bytes. Returns None if execution fails.
        """
        try:
            if self.device_ip == 'localhost':
                # 执行 adb 命令并捕获二进制输出
                result = subprocess.run(
                    [self.adb_path, '-s', f'{self.mac}'] + command,
                    capture_output=True,
                    check=True,
                    text=False  # 不进行文本解码，返回二进制数据
                )
            else:
                # 执行 adb 命令并捕获二进制输出
                result = subprocess.run(
                    [self.adb_path, '-s', f'{self.device_ip}:{self.port}'] + command,
                    capture_output=True,
                    check=True,
                    text=False  # 不进行文本解码，返回二进制数据
                )
            return result.stdout  # 返回二进制输出
        except subprocess.CalledProcessError as e:
            print(f"Error executing adb command: {e}")
            return None
        
    def adb_change_device_resolution(self):
        """
        Changes the device's resolution and density.

        Note: The implementation currently uses hardcoded values from self.screen_width,
        self.screen_height, and self.dpi which are set in __init__.
        """
        # 获取设备的屏幕分辨率和 DPI
        screen_info = self.run_adb_command(['shell', 'wm size {self.screen_width}x{self.screen_height} && wm density {self.dpi}'])
        print(screen_info)
        #screen_info = screen_info.split()
        #self.screen_width, self.screen_height = map(int, screen_info[2].split('x'))
        #self.dpi = int(screen_info[5])
        #print(f"设备分辨率: {self.screen_width}x{self.screen_height}")
        #print(f"设备 DPI: {self.dpi}")


        
        
    def adb_click_raw(self, x, y, duration=0):
        """
        Performs a click action on the screen using absolute coordinates.

        Args:
            x (int): The x-coordinate of the click.
            y (int): The y-coordinate of the click.
            duration (float, optional): Duration to wait after the click, in seconds. Defaults to 0.
        """
        self.run_adb_command(['shell', f'input tap {x} {y}'])
        if duration != 0:
            time.sleep(duration)

    def adb_swipe_raw(self, x1, y1, x2, y2, duration):
        """
        Performs a swipe action on the screen using absolute coordinates.

        Args:
            x1 (int): The starting x-coordinate.
            y1 (int): The starting y-coordinate.
            x2 (int): The ending x-coordinate.
            y2 (int): The ending y-coordinate.
            duration (int): The duration of the swipe in milliseconds.
        """
        self.run_adb_command(['shell', f'input swipe {x1} {y1} {x2} {y2} {duration}'])

    def adb_click(self, x, y, duration=0):
        """
        Performs a click action on the screen using relative coordinates (0.0 to 1.0).

        Args:
            x (float): The relative x-coordinate (0.0 to 1.0).
            y (float): The relative y-coordinate (0.0 to 1.0).
            duration (float, optional): Duration to wait after the click, in seconds. Defaults to 0.
        """
        self.run_adb_command(['shell', f'input tap {int(x * self.screen_width)} {int(y * self.screen_height)}'])
        if duration != 0:
            time.sleep(duration)

    def adb_swipe(self, x1, y1, x2, y2, duration):
        """
        Performs a swipe action on the screen using relative coordinates (0.0 to 1.0).

        Args:
            x1 (float): The starting relative x-coordinate.
            y1 (float): The starting relative y-coordinate.
            x2 (float): The ending relative x-coordinate.
            y2 (float): The ending relative y-coordinate.
            duration (int): The duration of the swipe in milliseconds.
        """
        self.run_adb_command([
            'shell',
            f'input swipe {int(x1 * self.screen_width)} {int(y1 * self.screen_height)} '
            f'{int(x2 * self.screen_width)} {int(y2 * self.screen_height)} {duration}'
        ])
    
    def adb_input_text(self, text):
        """
        Inputs text into the device.

        Args:
            text (str): The text string to input.
        """
        self.run_adb_command(['shell', f'input text {text}'])
    
    def adb_keyevent(self, keycode):
        """
        Sends a key event to the device.

        Args:
            keycode (int): The keycode representing the key event (e.g., 3 for HOME, 4 for BACK).
        """
        self.run_adb_command(['shell', f'input keyevent {keycode}'])

    def adb_screencap_raw(self):
        """
        Captures the screen content and returns it as a PIL Image.

        Returns:
            PIL.Image.Image: The captured screenshot in RGBA format.

        Raises:
            AssertionError: If the pixel format returned by screencap is not supported (not 1).
        """
        # 获取截图的二进制数据
        img_data = self.run_adb_command_bin(['shell', 'screencap'])
        img_data = img_data.replace(b'\r\n', b'\n') # 将 Windows 格式的换行符替换为 Unix 格式
        width = int.from_bytes(img_data[0:4], "little")
        height = int.from_bytes(img_data[4:8], "little")
        pixel_format = int.from_bytes(img_data[8:12], "little")
        print(width, height, pixel_format)
        # 确保像素格式为 RGBA_8888
        assert pixel_format == 1, "unsupported pixel format: %s" % pixel_format
        # 使用 PIL 解析原始图像数据
        img = PIL.Image.frombuffer(
            "RGBA", (width, height), img_data[12:], "raw", "RGBX", 0, 1
            ).convert("RGBA")
        return img
    
    def get_uixml_via_stdout(self):
        """
        Dumps the UI hierarchy (XML) via standard output without saving to a file on the device.

        Returns:
            str: The XML string of the UI hierarchy, or None if failed.
        """
        command = ['shell', 'sh', '-c',
                '"uiautomator dump /sdcard/ui.xml && cat /sdcard/ui.xml && rm /sdcard/ui.xml"']
        
        result = self.run_adb_command_bin(command)
        
        if result is not None:
            try:
                xml_str = result.decode('utf-8', errors='ignore')
                # 清理前缀信息，只保留从 '<?xml' 开始的部分
                xml_start = xml_str.find('<?xml')
                if xml_start != -1:
                    return xml_str[xml_start:].strip()
                else:
                    print("Warning: XML header not found in ADB output.")
                    return None
            except UnicodeDecodeError as e:
                print(f"Decode error: {e}")
                return None
        else:
            return None


    
    def adb_read_xml(self, path):
        """
        Reads an XML file from the device using root permissions.

        Args:
            path (str): The path to the XML file on the device.

        Returns:
            str: The content of the XML file.
        """
        xml_data = self.run_adb_command(['shell', f"su  -c 'cat {path}'"])
        return xml_data
    
    def qidongapp(self, package_name = 'jp.pokemon.pokemontcgp' ,activity_name = 'com.unity3d.player.UnityPlayerActivity'):
        """
        Starts an application on the device.

        Args:
            package_name (str, optional): The package name of the app. Defaults to 'jp.pokemon.pokemontcgp'.
            activity_name (str, optional): The main activity name of the app. Defaults to 'com.unity3d.player.UnityPlayerActivity'.
        """
         # 应用包名
        #activity_name = 'com.unity3d.player.UnityPlayerActivity'  # 主活动类名
        #Adbtools(host, port).connect()
        self.run_adb_command(['shell', f'am start -n {package_name}/{activity_name}'])  # 启动应用
        print(f"启动 {package_name} 成功")
    
    def guanbiapp(self,package_name = 'jp.pokemon.pokemontcgp'):
        """
        Force stops an application on the device.

        Args:
            package_name (str, optional): The package name of the app to stop. Defaults to 'jp.pokemon.pokemontcgp'.
        """
        self.run_adb_command(['shell', f'am force-stop {package_name}'])

    def delet_file(self,path):
        """
        Deletes a file or directory on the device using root permissions.

        Args:
            path (str): The path of the file or directory to delete.
        """
        self.run_adb_command(['shell', f"su -c 'rm -r  {path}'"])
        #self.device.shell("su -c \'rm -r  path\'")
        #Adbtools(host, port).shell("su -c 'rm -r  /data/data/jp.pokemon.pokemontcgp/shared_prefs/deviceAccount:.xml'")
        
    def HelloWorld(self):
        """
        A simple test method to verify class functionality.

        Returns:
            str: The string "Hello World".
        """
        print("Hello World")
        return "Hello World"
    
