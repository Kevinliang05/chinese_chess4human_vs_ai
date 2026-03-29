# 象棋游戏 - 阿里百炼平台适配更新

## 更新内容

已将游戏适配为仅支持阿里百炼平台的模型。

### 支持的模型列表

| 模型 | 说明 | 推荐用途 |
|------|------|---------|
| **qwen-max** | 通义千问最大模型 | 最佳棋力，推荐 |
| **qwen-plus** | 通义千问增强模型 | 平衡性能和速度 |
| **qwen-turbo** | 通义千问快速模型 | 快速响应 |
| **qwen-long** | 通义千问长文本模型 | 处理长上下文 |
| **qwen-vl-max** | 通义千问视觉最大模型 | 多模态任务 |
| **qwen-vl-plus** | 通义千问视觉增强模型 | 多模态任务 |

### 默认模型

- **qwen-max** - 提供最佳的象棋决策能力

---

## 配置说明

### 获取API Key和URL

1. 访问 [阿里百炼平台](https://bailian.aliyun.com/)
2. 创建API Key
3. 获取API调用地址

### 游戏设置步骤

1. 启动游戏: `python main.py`
2. 在右侧"AI设置"面板中:
   - **API Key**: 填入你的阿里百炼API Key
   - **API URL**: 填入API调用地址 (例如: https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation)
   - **模型类型**: 选择合适的模型 (默认: qwen-max)
3. 点击"保存设置"
4. 开始游戏

### 配置文件格式

config.json:
```json
{
  "api_key": "your_alibaba_api_key",
  "api_url": "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
  "model": "qwen-max"
}
```

---

## 更新的文件

| 文件 | 更新内容 |
|------|---------|
| main.py | 更新模型下拉列表为阿里百炼模型 |
| config.py | 默认模型改为 qwen-max |
| test_model.py | 更新测试用例为阿里百炼模型 |

---

## 测试验证

✓ 所有测试通过
✓ 6个阿里百炼模型可用
✓ 配置保存/加载正确
✓ 移动解析正常

---

## 使用建议

### 模型选择建议

- **象棋游戏**: 推荐使用 **qwen-max** 或 **qwen-plus**
- **快速测试**: 可使用 **qwen-turbo**
- **多模态任务**: 使用 **qwen-vl-max** 或 **qwen-vl-plus**

### 性能对比

| 模型 | 速度 | 质量 | 成本 |
|------|------|------|------|
| qwen-max | 中等 | 最高 | 最高 |
| qwen-plus | 快 | 高 | 中等 |
| qwen-turbo | 最快 | 中等 | 最低 |

---

## 常见问题

### Q: 如何获取API Key?
A: 访问阿里百炼平台官网，注册账户后在控制台创建API Key。

### Q: API URL应该填什么?
A: 根据你使用的服务类型填入对应的API地址。通常为:
- 文本生成: `https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation`

### Q: 哪个模型最适合象棋游戏?
A: **qwen-max** 提供最佳的棋力，但成本较高。**qwen-plus** 是性能和成本的平衡选择。

### Q: 可以切换模型吗?
A: 可以。在游戏设置中选择不同的模型，点击"保存设置"即可。

---

## 游戏已准备就绪！

现在你可以使用阿里百炼平台的模型与AI对战象棋了。
