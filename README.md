# Castfolio · 角色模卡

从一张参考图或一段描述开始。先看基础模卡，确认造型后，再生成包含人物、造型和表演三章的 PDF 与独立图片。

## 安装

将下面一段复制到电脑上的 Codex 聊天里。

> 请用 $skill-installer 安装 https://github.com/palmerqwer/castfolio/tree/main/character-card 到我的个人技能目录。如果已有同名技能，请先备份再更新。完成后检查 SKILL.md 和 references 目录。

安装后新开聊天，上传参考图，发送下面这句。

> 用 $character-card 做完整人设 PDF，跳过尺寸，先给我看基础模卡。

需要保留插画笔触时，补一句「沿用原画风」。只需要单图时，直接说「只做一张基础模卡」。看到初稿后可指定修改部位，回复「确认」进入完整制作。

## 生图与本地复核

默认使用 Google Nano Banana Pro（`gemini-3-pro-image`）。需要你自己的 Gemini 生图连接。参考图和提示会发送给 Google，可能产生费用。没有接入时，可在指令里指定使用 Codex 内置生图工具。生成 PDF 需要可用的本地排版环境。

[DeepFace 安装说明](DeepFace.txt)介绍可选的本地人脸一致性复核。未安装时采用目检。技能不含密钥、照片或模型权重。
