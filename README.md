# IP广播对讲融合调度软件用户手册



## 目录

- [台式话     站](docs/台式话站.md)
- [调度台登录](docs/调度台登录.md)
- [首页](docs/首页.md)
- [融合通讯系统](docs/融合通讯系统.md)
- [会议室](docs/会议室.md)
- [广播任务](docs/广播任务.md)
- [调度通知](docs/调度通知.md)
- [预案](docs/预案.md)
- [报警](docs/报警.md)
- [视频](docs/视频.md)
- [电子地图](docs/电子地图.md)
- [离线地图](docs/离线地图.md)
- [协同任务](docs/协同任务.md)
- [媒体库](docs/媒体库.md)
- [拍传记录](docs/拍传记录.md)
- [联系人](docs/联系人.md)
- [系统管理](docs/系统管理/系统概况.md)
    - [系统概况](docs/系统管理/系统概况.md)
    - [组织信息](docs/系统管理/组织信息.md)
    - [报表管理](docs/系统管理/报表管理.md)
    - [PBX管理](docs/系统管理/PBX管理.md)

## 项目结构

- `docs/`: 存放文档 Markdown 文件
- `images/`: 存放图片资源
- `files/`: 存放附件文件

## 文档导出

本项目包含一个辅助脚本 `merge_docs.py`，用于将分散的文档章节合并为一个完整的 Markdown 文件，便于导出为 PDF 或 Word 格式。

### 1. 合并文档

运行以下命令生成完整版 Markdown 文件 `dispatcher-user-manual-complete.md`：

```bash
python3 merge_docs.py
```

### 2. 转换为其他格式 (可选)

如果您的系统中安装了 [Pandoc](https://pandoc.org/)，可以使用以下命令将合并后的文档转换为 Word 或 HTML：

**导出为 Word (.docx):**
```bash
pandoc dispatcher-user-manual-complete.md -o dispatcher-user-manual.docx
```

**导出为 HTML:**
```bash
pandoc dispatcher-user-manual-complete.md -s -o dispatcher-user-manual.html --metadata title="IP广播对讲融合调度软件用户手册"
```

> **提示**: 生成的 HTML 文件可以直接在浏览器中打开，然后通过打印功能 (Ctrl+P / Cmd+P) 另存为 PDF。

