import subprocess
import locale


def get_vpn_list():
    default_encoding = locale.getpreferredencoding(False) or 'gbk'
    status_keywords = [
        "已连接", "Connected", "已断开", "Disconnected", "命令已完成",
        "媒体已断开", "没有连接", "No connections"
    ]

    try:
        result = subprocess.run(
            ["rasdial"],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            errors='ignore'
        )
        output = result.stdout + result.stderr
        names = []
        for line in output.split("\n"):
            line = line.strip()
            if not line:
                continue
            if any(kw in line for kw in status_keywords):
                continue
            if "VPN 连接" in line or "Remote Access" in line:
                continue
            parts = line.split()
            if parts:
                name = parts[0].strip()
                if name and not any(kw in name for kw in status_keywords):
                    names.append(name)
        if names:
            return names
    except Exception:
        pass

    try:
        result = subprocess.run(
            ["powershell", "-Command",
             "(Get-VpnConnection -AllUserConnection).Name | ForEach-Object { $_ }"],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            errors='ignore'
        )
        if result.returncode == 0 and result.stdout.strip():
            names = [n.strip() for n in result.stdout.strip().split("\n") if n.strip()]
            if names:
                return names
    except Exception:
        pass

    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "[System.Net.NetworkInformation.Network]::GetAllNetworkInterfaces() | "
             "Where-Object { $_.Description -like '*VPN*' -or $_.Description -like '*虚拟专用网*' } | "
             "ForEach-Object { $_.Name }"],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            errors='ignore'
        )
        if result.returncode == 0 and result.stdout.strip():
            return [n.strip() for n in result.stdout.strip().split("\n") if n.strip()]
    except Exception:
        pass

    return []


def get_vpn_status(vpn_name):
    if not vpn_name:
        return "disconnected"

    default_encoding = locale.getpreferredencoding(False) or 'gbk'

    try:
        result = subprocess.run(
            ["rasdial"],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            errors='ignore'
        )
        output = result.stdout + result.stderr

        lines = output.split("\n")
        for line in lines:
            if vpn_name in line:
                if "Connected" in line or "已连接" in line:
                    return "connected"
                if "命令已完成" not in line and "Disconnected" not in line and "已断开" not in line:
                    return "connected"
    except Exception:
        pass

    return "disconnected"


def connect_vpn(vpn_name):
    if not vpn_name:
        return False, "未选择VPN"

    default_encoding = locale.getpreferredencoding(False) or 'gbk'

    try:
        result = subprocess.run(
            ["rasdial", vpn_name],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            timeout=30,
            errors='ignore'
        )
        output = result.stdout + result.stderr

        if "已连接" in output or "Connected" in output or result.returncode == 0:
            return True, "连接成功"
        else:
            return False, output if output else "连接失败"
    except subprocess.TimeoutExpired:
        return False, "连接超时"
    except Exception as e:
        return False, str(e)


def disconnect_vpn(vpn_name):
    if not vpn_name:
        return False, "未选择VPN"

    default_encoding = locale.getpreferredencoding(False) or 'gbk'

    try:
        result = subprocess.run(
            ["rasdial", vpn_name, "/disconnect"],
            capture_output=True,
            text=True,
            encoding=default_encoding,
            creationflags=subprocess.CREATE_NO_WINDOW,
            timeout=30,
            errors='ignore'
        )
        output = result.stdout + result.stderr

        if "已断开" in output or "Disconnected" in output or "命令已完成" in output or result.returncode == 0:
            return True, "已断开"
        else:
            return False, output if output else "断开失败"
    except subprocess.TimeoutExpired:
        return False, "断开超时"
    except Exception as e:
        return False, str(e)


def toggle_vpn(vpn_name):
    status = get_vpn_status(vpn_name)
    if status == "connected":
        return disconnect_vpn(vpn_name)
    else:
        return connect_vpn(vpn_name)
