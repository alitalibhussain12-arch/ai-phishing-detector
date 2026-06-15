document.addEventListener("DOMContentLoaded", function () {
  const fileInput = document.getElementById("email_file");
  const textArea = document.getElementById("email_content");
  if (fileInput && textArea) {
    fileInput.addEventListener("change", function () {
      if (this.files.length) {
        textArea.value = "";
      }
    });
  }
});
