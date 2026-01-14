# 无关 -–- 关于内容自动更新系统（CUP）  
> 汉化标题：无关 -–- 关于内容自动更新系统（CUP）  
> 原文标题：Unrelated-–-About-content-auto-updates-system-(CUP)  
> 汉化更新时间：2026-01-14 12:00:00 +0800  
> 英文原文最新更新时间：2022-06-13 01:18:53 +0300  

# 这是什么？

内容自动更新系统（CUP）是 Content Manager 的一项新功能，允许自动接收有关汽车、赛道和应用（以后会加入更多）更新的通知和更新提议。要使其工作，mod 作者需要发布有关其内容最新版本的信息以及获取该更新的链接。

# 如果你在安装 mod

有时，对于某些 mod，你可能会看到类似如下的提示：

<a href="https://i.imgur.com/4ivjaJG.png" target="_blank"><img src="https://i.imgur.com/4ivjaJG.png" width="400" /></a>

或者，如果发现了新版本，Content Manager 会在主菜单中通知你：

<a href="https://i.imgur.com/OeUcxSi.png" target="_blank"><img src="https://i.imgur.com/OeUcxSi.png" width="400" /></a>

点击那些带绿色箭头的按钮会启动下载，或在浏览器中打开可以获取更新的页面（用于付费 mod 等）。即使 CM 自动开始下载更新，你仍需要像往常一样在主菜单中确认安装。至少目前是这样的系统。这些按钮也带有右键菜单：

<a href="https://i.imgur.com/8D4390f.png" target="_blank"><img src="https://i.imgur.com/8D4390f.png" width="400" /></a>

在这里，你可以跳过某次更新、阻止整个 mod 接收更新，或者如果链接无法使用或不包含正确的更新，可以将更新标记为损坏。请记住，mod 作者注册新版本时会提供获取更新的 URL，我们都可能偶尔出错，所以你可以使用该选项告诉作者出现了问题。

# 如果你在制作 mod

请联系我，我会把你加入注册新更新的系统。这个系统做得很粗糙，但看起来能工作。我不擅长做这些服务器端的东西。

加入系统后，点击此处添加新条目：

<a href="https://i.imgur.com/xyBFMYV.png" target="_blank"><img src="https://i.imgur.com/xyBFMYV.png" width="400" /></a>

在弹出的窗口中，选择类型并以小写输入 ID（即文件夹名称）。请注意：与其他字段不同，类型和 ID 以后**不能**更改。之后点击“Add new item”，添加后填写其余信息：

<a href="https://i.imgur.com/Cw4liLT.png" target="_blank"><img src="https://i.imgur.com/Cw4liLT.png" width="400" /></a>

- **Name**：普通的可读名称，在界面中显示；
- **Version**（必填）：你的项目的最新版本，使用应用可比较的常规格式（它会寻找数字并比较对应的数字）；
- **Update URL**（必填）：当用户按下带绿色箭头的更新按钮时打开的 URL。可以是下载链接或带有更新说明的网页（用于付费 mod，请参见提示获取更多信息）；
- **Information URL**：包含有关该项目详细信息的 URL；
- **Other IDs**：如果你的更新包含多个项目（例如，我们在同一压缩包中发布了 Peugeot 504 和 Peugeot 504 TN），在此处添加次要 ID（即文件夹名称），用逗号分隔；
- **Authors**、**changelog**：这里没什么特别的，但请尽量简短，界面空间有限。将所有额外细节放在网页上，也可以加一条说明写上“有关详细更新日志， [url="http://webpage/..."]点击此处[/url]”（此处可使用 BBCode）；
- **Limited** 选项：开启以将 URL 标记为非直接下载，用于付费 mod。如果开启，点击更新按钮将会在浏览器中打开该页面。否则，应用将开始下载；
- **Clean installation** 选项：开启以建议用户对新更新使用全新安装（将作为默认选项）；
- 右上角的开关：关闭以在注册表中完全隐藏该条目。

### 非常重要的提示

如果你希望用户能够自动下载更新，我建议你使用 Content Manager 能够平稳且可靠地下载的托管方式。以下是一些推荐方式：

- Google Drive（15 GB 免费）：即使第一次尝试失败，也允许从中断处继续下载；
- Mega.nz（15 GB 免费）：与其他服务不同，提供用于下载的合适 API，应该是最可靠的；
- OneDrive（5 GB 免费）：目前看起来工作良好；
- Yandex.Disk（10 GB 免费）：注意该服务在乌克兰被封禁，但除此之外运行顺利，有某种 API；
- Dropbox（2 GB 免费）：配额容易被用满，但其它方面很完美；
- MediaFire：目前似乎可用，但可能不太可靠；
- ShareMods：可用，但可能随时崩溃；
- 直接链接：当然，如果可能的话，这是最佳方式。

当然，有一些专门托管 Assetto Corsa mod 的网站，但不幸的是它们与 Content Manager 不兼容，因此如果不能重新上传，最好将更新设置为受限模式。但在这种情况下我仍强烈建议重新上传更新。

### 其他提示

- 如果你在同一个压缩包中包含多个汽车、赛道或应用，仅为第一个创建条目，并在“Other IDs”部分列出其他项目。或者，如果你有额外时间，也可以为每个项目创建单独条目，但优势不大。
- Content Manager 在“%LOCALAPPDATA%\AcTools Content Manager\Temporary\CUP”中缓存有关更新的信息（将此路径复制粘贴到 Windows 资源管理器中，它会找到正确的文件夹）若干小时。要检查更新是否有效，删除该文件夹并重启应用。
- 用户名全部为小写，因为我不擅长编写这些功能。

# 如果你想为你的网站制作自己的更新注册表

如果是这样，请联系我。API 非常非常简单，基本上就是四个不同的请求：列出全部、获取单个信息、下载链接（重定向到实际 URL）以及用于投诉的 POST 请求。

# 最后一件事

CUP 表示 Content Updates，姑且称之为 Project。我在 2018 年做了这个系统，忘了最后一个字母代表什么。