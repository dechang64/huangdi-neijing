# 黄帝内经跨学科解读平台

德昌药方 × 脑科学 × 植物学 × 心理学 × 道德经

基于徐德昌教授1993-1994年FoxBase方剂数据库，30年后的科学注解。

## 数据来源

- `德昌药方/` — 1993-1994年FoxBase原始文件（DBF + PRG）
- `structured_data.json` — 结构化方剂数据（203个方剂）
- `ymg_full.txt` — 药方全文（185,218字）
- `ymgs_full.txt` — 药方全文缩编（59,230字）

## 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 部署

推送到GitHub后，在 [share.streamlit.io](https://share.streamlit.io) 连接仓库即可自动部署。

## 团队

- 徐德昌（植物学博士 × 心理咨询师 × AI教授）— 方剂数据库 + 跨学科解读
- 赵崇学 — FoxBase程序开发（1993）
