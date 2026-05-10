async function on_load_image(elem_id, image_elem_id) {
  const imgEl = document.querySelector("#" + image_elem_id + " img");
  if (!imgEl) return;

  const dataUrl = imgEl.src;  // "data:image/png;base64,...."
  // console.log("Received image:", dataUrl);

  const res = await fetch(dataUrl);

  const blob = await res.blob();
  const file = new File([blob], "img.png", {type: blob.type});
  const dt = new DataTransfer();
  dt.items.add(file);

  const input = document.querySelector("#" + elem_id + " input[type=file]");

  input.files = dt.files;
  input.dispatchEvent(new Event("change", {bubbles:true}));
}
