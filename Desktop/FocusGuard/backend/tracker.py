import psutil
import time

def get_active_apps():
    apps = []
    for proc in psutil.process_iter(['name']):
        try:
            apps.append(proc.info['name'])
        except:
            pass
    return list(set(apps))

def track_usage(duration=5):
    usage = {}
    start = time.time()

    while time.time() - start < duration:
        apps = get_active_apps()
        for app in apps:
            usage[app] = usage.get(app, 0) + 1
        time.sleep(1)

    return usage