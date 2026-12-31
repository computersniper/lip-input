# Lip Input 开发交接

先读 README.md、docs/architecture.md 和 docs/roadmap.md。模型工作另读 docs/models.md。

1. 从任务表认领一个编号，在独立分支开发，示例为 feat/B-cnvsrc。只改负责目录和 tests/test_b_*.py 等对应测试。所需目录在首次提交时创建。
2. 共享边界见 lipinput/contracts.py 与 lipinput/review.py。接口变更单独提 PR，附调用方迁移说明，避免多个分支各自改协议。
3. 未完成的上游使用显式标注的模拟对象。模型测试与无依赖单元测试分开，说明缺哪些权重和设备。不要把模拟输出计入识别成绩。
4. 运行 python -m unittest discover -s tests -v 和 python -m lipinput。手动验证先确认无效、选择后确认一次、取消不写入。新增硬件功能记录平台与手测结果。
5. PR 写明任务编号、改动、验收证据、未解决事项及下一步。不要提交个人录像、口型帧、对话、密钥、模型权重或本机路径。

可直接分派的示例任务

> 认领 B，按 docs/models.md 在 lipinput/models/ 实现 Recognizer。先提交无权重测试及加载错误处理，再记录一次本机真实推理。保持 Review 接口不变。
