const darkMode = window.matchMedia?.('(prefers-color-scheme: dark)')?.matches;

const initEditor = () => {
  const cm = CodeMirror.fromTextArea(document.getElementById("editor"), {
    mode: "python",
    indentUnit: 4,
    lineNumbers: true,
    theme: darkMode ? "one-dark" : "default",
    lineWrapping: true,
    extraKeys: {
      Tab: function(cm) {
        if (cm.somethingSelected()) {
          cm.indentSelection("add");
        } else {
          var spaces = Array(cm.getOption("indentUnit") + 1).join(" ");
          cm.replaceSelection(spaces, "end", "+input");
        }
      }
    }
  });

  cm.on('beforeChange', function(cm, change) {
    console.log('beforeChange', change);
    const lineCount = cm.lineCount();
    if (change.from.line < beginEdit.value || change.to.line < beginEdit.value) {
      change.cancel();
    }
    if (change.from.line >= lineCount - endEdit.value || change.to.line >= lineCount - endEdit.value) {
      change.cancel();
    }
  });

  cm.on('change', function(cm) {
    console.log('change');
    cm.save();

    updateMarkedLines();
  });

  cm.on("paste", function(cm, event) {
    console.log('paste', event);
    // event.preventDefault();
  });

  return cm;
}

let editor = initEditor();
let code = document.getElementById('editor').innerText;

const updateMarkedLines = () => {
  const lineCount = editor.lineCount();
  for (let i = 0; i < lineCount; i++) {
    if (i >= beginEdit.value && i < lineCount - endEdit.value) {
      editor.addLineClass(i, "wrap", "mark");
    } else {
      editor.removeLineClass(i, "wrap", "mark");
    }
  }
}
updateMarkedLines();
