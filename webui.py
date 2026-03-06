import os
import json
import threading
import logging
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'unipus_ai_secret_key'

# 配置文件路径
CONFIG_PATH = 'config.json'
# 日志目录
LOGS_DIR = 'logs'

# 全局变量，用于控制程序运行
is_running = False
runner_thread = None
# 验证码处理状态
verification_required = False
verification_completed = False
verification_callback = None
# 全局bot实例引用
global_bot = None

# 确保日志目录存在
os.makedirs(LOGS_DIR, exist_ok=True)

# 配置logger
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(LOGS_DIR, f'webui_{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log')),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('webui')

# 读取配置
def read_config():
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

# 保存配置
def save_config(config):
    with open(CONFIG_PATH, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

# 获取最近的日志文件（本次运行的）
def get_latest_log():
    log_files = [f for f in os.listdir(LOGS_DIR) if f.endswith('.log')]
    if not log_files:
        return None
    # 按修改时间排序，返回最新的
    log_files.sort(key=lambda x: os.path.getmtime(os.path.join(LOGS_DIR, x)), reverse=True)
    return log_files[0]

# 读取日志文件内容
def read_log(log_file):
    log_path = os.path.join(LOGS_DIR, log_file)
    if os.path.exists(log_path):
        try:
            with open(log_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            return f"Error reading log file: {str(e)}"
    return "Log file not found"

# 验证码回调函数
def verification_callback_func(status):
    global verification_required, verification_completed
    if status == 'verification_needed':
        verification_required = True
        verification_completed = False
        print("验证码验证需要手动处理")

# 运行主程序
def run_main():
    global is_running, verification_completed
    print("开始运行主程序...")
    try:
        import importlib.util
        import sys
        
        print("正在导入Unipus_v1.0模块...")
        # 动态导入Unipus_v1.0模块
        spec = importlib.util.spec_from_file_location("Unipus_v1_0", "Unipus_v1.0.py")
        main_program = importlib.util.module_from_spec(spec)
        sys.modules["Unipus_v1_0"] = main_program
        spec.loader.exec_module(main_program)
        
        print("创建UCampusBot实例...")
        # 创建bot实例并设置回调
        global global_bot
        global_bot = main_program.UCampusBot(logger=logger)
        global_bot.webui_callback = verification_callback_func
        global_bot.verification_completed = False
        
        print("启动主程序...")
        # 运行程序
        result = global_bot.start()
        print(f"主程序运行完成，结果: {result}")
    except Exception as e:
        print(f"Error running main program: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        print("主程序运行结束，清理状态...")
        is_running = False
        verification_required = False
        verification_completed = False
        global_bot = None
        print("状态清理完成")

@app.route('/')
def index():
    config = read_config()
    global verification_required
    return render_template('index.html', config=config, is_running=is_running, verification_required=verification_required)

@app.route('/update_config', methods=['POST'])
def update_config():
    config = read_config()
    
    # 更新配置
    config['username'] = request.form.get('username', config.get('username', ''))
    config['password'] = request.form.get('password', config.get('password', ''))
    config['api_key'] = request.form.get('api_key', config.get('api_key', ''))
    config['url'] = request.form.get('url', config.get('url', ''))
    config['target_course'] = request.form.get('target_course', config.get('target_course', ''))
    config['learning_strategy'] = request.form.get('learning_strategy', config.get('learning_strategy', 'learn_all'))
    config['timeout'] = int(request.form.get('timeout', config.get('timeout', 10)))
    config['max_tokens'] = int(request.form.get('max_tokens', config.get('max_tokens', 2000)))
    config['temperature'] = float(request.form.get('temperature', config.get('temperature', 0.3)))
    config['token_full'] = request.form.get('token_full', config.get('token_full', ''))
    
    save_config(config)
    flash('配置更新成功！', 'success')
    return redirect(url_for('index'))

@app.route('/logs')
def logs():
    latest_log = get_latest_log()
    log_content = ""
    if latest_log:
        log_content = read_log(latest_log)
    return render_template('logs.html', log_file=latest_log, log_content=log_content)

@app.route('/start')
def start():
    global is_running, runner_thread
    if not is_running:
        is_running = True
        runner_thread = threading.Thread(target=run_main, daemon=True)
        runner_thread.start()
        flash('程序已启动！', 'success')
    else:
        flash('程序已经在运行中！', 'info')
    return redirect(url_for('index'))

@app.route('/stop')
def stop():
    global is_running
    # 这里只是设置标志，实际停止需要在主程序中处理
    is_running = False
    flash('程序已停止！', 'success')
    return redirect(url_for('index'))

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    global verification_required, verification_completed, global_bot
    # 标记验证码验证完成
    verification_completed = True
    verification_required = False
    
    # 处理验证码输入
    if request.method == 'POST':
        verification_code = request.form.get('verification_code', '').strip()
        if verification_code:
            print(f"收到验证码输入: {verification_code}")
            # 更新bot实例的验证码
            try:
                if global_bot:
                    global_bot.verification_code = verification_code
                    print("Bot verification code updated successfully")
            except Exception as e:
                print(f"Error updating bot verification code: {str(e)}")
    
    # 更新bot实例的状态
    try:
        if global_bot:
            global_bot.verification_completed = True
            print("Bot verification status updated successfully")
    except Exception as e:
        print(f"Error updating bot verification status: {str(e)}")
    
    flash('验证码验证完成！程序继续运行。', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
