import os
import gradio as gr
from PIL import Image
from psd_tools import PSDImage
from csp_tool import CspTool
import cv2

from modules import script_callbacks, shared


IMAGE_PATH_KEY = "image_loader_image_path"


def load_image_from_path(path):
    if not path:
        print("path does not exist")
        return gr.update()
    path = path.strip()
    if not os.path.isfile(path):
        print(f"[path2img2img] file not found: {path}")
        return gr.update()
    try:
        if path.endswith(".psd"):
            psd = PSDImage.open(path)
            img = psd.composite()
        elif path.endswith(".clip"):
            csp_tool = CspTool(path)
            thumbnail_image = csp_tool.get_thumbnail_image()
            rgb_image = cv2.cvtColor(thumbnail_image, cv2.COLOR_BGR2RGB)
            img = Image.fromarray(rgb_image)
        else:
            img = Image.open(path).convert("RGB")
        shared.opts.data[IMAGE_PATH_KEY] = path
        # print(shared.config_filename)
        shared.opts.save(shared.config_filename)
        return img

    except Exception as e:
        print(f"failed to load: {e}")
        return gr.update()

def make_component(elem_id, image_elem_id):
    visible_image = False

    with gr.Accordion("Image Loader", open=True):
        with gr.Row(variant='compact'):
            text_box = gr.Textbox(shared.opts.data.get(IMAGE_PATH_KEY), label="Image file path", scale=15)

            button = gr.Button("Load", variant='primary', size="sm", scale=1, min_width=80)

        out = gr.Image(type="pil", elem_id=image_elem_id, visible=visible_image)
        text_box_elem_id = gr.Textbox(elem_id, visible=False)
        text_box_image_elem_id = gr.Textbox(image_elem_id, visible=False)

        button.click(fn=load_image_from_path, inputs=[text_box], outputs=[out]
                     ).then(fn=None, inputs=[text_box_elem_id, text_box_image_elem_id], outputs=None, _js="on_load_image")


    # Prevent settings from being saved to ui-config.json
    text_box.do_not_save_to_config = True

def after_component_callback(component, **kwargs):
    """Add UI directly within the img2img tab"""
    elem_id = kwargs.get('elem_id', None)

    # Find the image component in the img2img tab
    if elem_id == 'img2img_image':
        # Add a custom UI after this component
        image_elem_id = "image_loader_ext_img2img_img"
        make_component(elem_id, image_elem_id)
    elif elem_id == 'img2img_sketch':
        image_elem_id = "image_loader_ext_sketch_img"
        make_component(elem_id, image_elem_id)
    elif elem_id == 'img2maskimg':
        image_elem_id = "image_loader_ext_inpaint_img"
        make_component(elem_id, image_elem_id)
    elif elem_id == 'inpaint_sketch':
        image_elem_id = "image_loader_ext_inpaint_sketch_img"
        make_component(elem_id, image_elem_id)
    elif elem_id == 'img_inpaint_base':
        image_elem_id = "image_loader_ext_inpaint_upload_img"
        make_component(elem_id, image_elem_id)

# Register Callback
script_callbacks.on_after_component(after_component_callback)

