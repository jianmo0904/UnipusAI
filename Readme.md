# U校园AI版刷课脚本

> fork自 [UnipusAI](https://github.com/Zzj-klwgxdz/UnipusAI)，经过二次开发适配视听说教程

## 🌟 项目简介

本项目是一个基于AI的U校园自动刷课脚本，通过Selenium模拟浏览器操作，结合OpenAI API实现自动答题，帮助用户解放双手，高效完成课程学习。

## 📋 主要功能

- **全自动操作**：模拟浏览器登录、导航、答题等操作，无需人工干预
- **AI智能答题**：接入OpenAI协议API，实现智能答题，提高正确率
- **多课程支持**：支持读写教程，适配视听说教程
- **防作弊机制**：内置token处理，绕过平台防作弊检测
- **WebUI界面**：提供友好的Web界面，方便配置和监控
- **讨论板处理**：自动复制他人回答并提交，模拟真实学习行为

## 🛠️ 使用技术

- **前端**：HTML, JavaScript, Tailwind CSS, Flask
- **后端**：Python 3.8+
- **自动化**：Selenium
- **AI接口**：OpenAI API

## 📦 环境依赖

- Python 3.8+
- Microsoft Edge浏览器
- Microsoft Edge WebDriver驱动程序
  - [点击下载](https://developer.microsoft.com/zh-cn/microsoft-edge/tools/webdriver)（需与浏览器版本匹配）

## 🚀 使用方法

### 方法一：使用WebUI界面（推荐）

1. 运行WebUI：
   ```bash
   python webui.py
   ```

2. 在浏览器中打开 `http://localhost:5000`

3. 在Web界面中：
   - 填写配置信息
   - 点击「保存配置」
   - 点击「启动程序」

4. 如有验证码，在Web界面中输入验证码并确认

### 方法二：命令行运行

1. 克隆仓库：
   ```bash
   git clone https://github.com/yourusername/UnipusAI.git
   cd UnipusAI
   ```

2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

3. 配置 `config.json`：
   - 填写账号密码
   - 配置API Key
   - 设置学习策略
   - 添加token_full

4. 运行程序：
   ```bash
   python Unipus_v1.0.py
   ```

### 方法三：使用可执行文件

1. 下载release中的 `dist.zip`
2. 解压文件
3. 编辑 `config.json` 配置文件
4. 运行 `UnipusAI.exe`

## ⚙️ 配置说明

在 `config.json` 中需要配置以下内容：

```json
{
  "username": "你的账号",
  "password": "你的密码",
  "api_key": "你的API Key",
  "url": "https://uai.unipus.cn/sso/index.html?service=https%3A%2F%2Fucloud.unipus.cn%2Fhome",
  "target_course": "新视野大学英语（第四版）视听说教程2",
  "learning_strategy": "learn_all",
  "timeout": 10,
  "max_tokens": 2000,
  "temperature": 0.3,
  "token_full": "你的token"
}
```

## 🔒 关于防作弊机制

- 本项目使用token绕过U校园AI版的防作弊检测
- **获取token方法**：
  1. 在浏览器中登录U校园
  2. 按F12打开开发者工具
  3. 在控制台输入 `localStorage.getItem('__token')` 并回车
  4. 将获取的token粘贴到 `config.json` 中的 `token_full` 字段
- token会不定期更新，若出现白屏情况，请重新获取并更新
- 感谢 [看了吴钩系钓舟](https://space.bilibili.com/556022848) 大佬的破解方法

## 📝 注意事项

- **重要**：启动程序后请不要操作浏览器，否则可能导致程序异常
- 确保网络连接稳定，避免因网络问题导致答题失败
- 定期更新token以确保程序正常运行
- 本程序仅供学习参考，请勿用于违规用途
- 视听说教程的支持可能存在部分限制，如有问题请反馈

## 🎯 功能特点

### AI答题
- 支持选择题、填空题、阅读题等多种题型
- 接入OpenAI协议API，智能分析题目并生成答案
- 自动填写答案并提交

### 讨论板处理
- 自动识别讨论板页面
- 提取他人回答内容
- 智能清理文本，去除用户名等无关信息
- 自动填写并提交回答

### WebUI界面
- 直观的配置界面
- 实时程序状态监控
- 验证码输入功能
- 日志查看功能

## 🤝 贡献指南

欢迎提交Issue和Pull Request，帮助改进项目！

## 📄 许可证

本项目采用 [MIT License](LICENSE) 开源协议。

## 🙏 致谢

- 感谢 [Zzj-klwgxdz](https://github.com/Zzj-klwgxdz) 提供的原始项目
- 感谢 [看了吴钩系钓舟](https://space.bilibili.com/556022848) 提供的防作弊解决方案
- 感谢所有为项目做出贡献的开发者
