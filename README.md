# Stable Diffusion WebUI Image Loader extension

This project is an image load extension for Stable Diffusion WebUI (AUTOMATIC1111 / Forge).
Add a button to the UI that allows you to load a specified source image with a single click in img2img or inpaint.
PSD and CLIP files can also be loaded.
This streamlines the process of generating images while making repeated edits in Photoshop or CLIP STUDIO.

[日本語(Japanese)](README-ja.md)

## Installation

1. Input 
   
   https://github.com/toriato/sd-webui-image-loader.git

   at 

   [Extensions] -> [Install from URL] -> [URL for extension's git repository].

   Press [Install] button
   - or clone this repository under `extensions/`
   ```
   $ git clone https://github.com/toriato/sd-webui-image-loader.git
   ```
     
2. Start or restart the WebUI.

3. 
```
ModuleNotFoundError: No module named 'psd_tools'
```
occurs.
   - If you have included the --skip-install option in commands such as webui-user.bat, remove it.

   - Alternatively, install it directly.
   ```
   pip install psd_tools
   ```

## Usage

An [Image Loader] will be added below the [img2img] -> [Generation].
Enter the file path of the image you want to load in the [Image file path] field, 
then click the [Load] button to load the image.

![screenshot](screenshot.png)


## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

## Third party notices

This project uses the following external libraries.  

| Reference                         | Version  | License Type | URL                                                  |
|-----------------------------------|----------|--------------|------------------------------------------------------|
| psd-tools                         | 1.15.0   | MIT          | https://github.com/psd-tools/psd-tools               |
| clip_studio_paint_tool            |          | MIT          | https://github.com/Kazuhito00/clip_studio_paint_tool |

For information on each license, please refer to the contents of the `licenses` folder.


