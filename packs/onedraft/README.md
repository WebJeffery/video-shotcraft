# OneDraft 动态版式

[在线预览](https://startmei.com/emotion/?pack=onedraft) · [风格样片](https://startmei.com/emotion/?pack=styles) · [上游](https://github.com/WebJeffery/onedraft)

本包收录 180 个独立的 HTML + GSAP 版式和 18 套 CSS 风格。保留原版式名称与可编辑 JSON。生成静音 MP4 后可以作为素材放进 Remotion 工程或剪辑时间线。原来的镜头卡仍通过仓库根目录的 gallery/api/library.json 查找。

## 在仓库根目录运行

需要 Node.js 24、Python 3.9+、带 libx264 和 libwebp 的 FFmpeg。可用环境变量 FFMPEG 指定可执行文件。首次安装会下载 Playwright Chromium。

```sh
npm ci --prefix packs/onedraft
npm --prefix packs/onedraft exec -- playwright install chromium
node scripts/catalog.mjs search 数据
node scripts/catalog.mjs build
node packs/onedraft/runtime/motion.mjs info onedraft/data-story
node packs/onedraft/runtime/motion.mjs preview onedraft/data-story
```

打开 packs/onedraft/out/data-story.mp4 查看 24 fps 预览。要制作自己的视频，复制示例后修改标题和数据，保留数组、数字和对象类型。空对象表示使用模板内置默认值，参数说明见对应 manifest.json。

```sh
cp packs/onedraft/templates/data-story/examples/apex-growth.json data.json
node packs/onedraft/runtime/motion.mjs render onedraft/data-story --style swiss --aspect 16x9 --data data.json --output result.mp4
```

正式渲染使用 30 fps。画幅参数可选 16x9、9x16、3x4。优先使用清单默认画幅，其他画幅、字体或自定义文本需要复查排版。竖版装饰框预留录屏窗口。双屏对比的网页预览填入演示图形，实际导出保留绿幕，传入图片请用 data URL。录屏圈注的 preview.json 是缩短后的示例。渲染器仅加载本地依赖，禁止外部网络资源。仅运行可信来源的模板。

## 维护与扩展

- 使用 python3 -B scripts/import-onedraft.py /path/to/onedraft 从可信上游更新。会加载其 Python 时长规则，覆盖导入文件。先核对上游变更，迁移后检查已删除的模板。源版本见 pack.json。导入代码将时长规则抽离，运行时不依赖 OneDraft 桌面应用。
- 每个模板有固定 ID、一个主分类和多个用途。catalog/categories.json 维护八类与 24 种用途的映射。翻译、分类、封面比例等本地修订放在 overrides.json，以完整 ID 为键。后续新包使用同一清单约定，并实现对应渲染器。
- 运行 node scripts/catalog.mjs validate 校验标识、分类、示例及风格，build 在 catalog/generated 下输出统一目录与搜索索引。模板内的 slot 表示片段位置，tone 表示调性，defaultStyle 才是实际风格。
- 运行 node packs/onedraft/runtime/motion.mjs batch --jobs 4 --changed 增量生成模板样片。运行 node packs/onedraft/runtime/style-samples.mjs 为每种风格输出同一折线图的独立样片。媒体仅在本地 out/，不要提交。上架前复核时长、字体、动作与封面。

## 署名

OneDraft © 2026 Rae Pam，模板与样式沿用 [MIT](LICENSE)。保留[第三方说明](THIRD_PARTY.md)。本包增加了目录清单、渲染适配与预览示例。霞鹜文楷按 [SIL OFL](fonts/LXGW-OFL.txt) 提供。GSAP 通过 npm 安装，适用[独立许可](https://gsap.com/standard-license/)。本仓库根许可证不替代这些许可。
