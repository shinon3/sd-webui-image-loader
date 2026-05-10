# Stable Diffusion WebUI Image Loader extension 

Stable Diffusion WebUI (AUTOMATIC1111 / Forge) 用の画像読み込み拡張機能です。
img2img や inpaintで、指定した元画像を、ワンクリックで読み込むボタンをUI上に追加します。
psdファイルやclipファイルも読み込み可能です。
PhotoshopやCLIP STUDIOで何度も修正しながら、画像生成を行う作業を効率化します。

## インストール方法

1. [Extensions] -> [Install from URL] -> [URL for extension's git repository] に

　　https://github.com/toriato/sd-webui-image-loader.git

　　を入力。 [Install] ボタンを押します。
   - もしくは、このリポジトリを [extensions/] 以下にクローンします。
   ```
   $ git clone https://github.com/toriato/sd-webui-image-loader.git
   ```
     
2. WebUIを起動、または、再起動します。

3. 
```
ModuleNotFoundError: No module named 'psd_tools'
```
のエラーが発生する場合。
   - webui-user.batなどのオプションで、 --skip-install をつけている場合は、外します。

   - または、直接インストールします。
   ```
   pip install psd_tools
   ```

## 利用方法

[img2img] -> [Generation] の画像選択の下に、[Image Loader] が追加されます。
[Image file path] に読み込む画像のファイルパスを入力して、[Load] ボタンを押すと、画像が読み込まれます。

![screenshot](screenshot.png)

## ライセンス

このプロジェクトはMITライセンスです。[LICENSE](LICENSE)

## サードパーティ依存ライブラリ  

本プロジェクトでは、以下の外部ライブラリを使用しています。  

| Reference                         | Version  | License Type | URL                                                  |
|-----------------------------------|----------|--------------|------------------------------------------------------|
| psd-tools                         | 1.15.0   | MIT          | https://github.com/psd-tools/psd-tools               |
| clip_studio_paint_tool            |          | MIT          | https://github.com/Kazuhito00/clip_studio_paint_tool |

それぞれのライセンスについては、licensesフォルダ以下を参照してください。


