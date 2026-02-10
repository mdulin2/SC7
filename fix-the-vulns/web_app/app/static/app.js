function getEditorCode() {
  return document.getElementById('editor-iframe').contentWindow.editor.value;
}

let errorSnackTimeout = 0;
let messageSnackTimeout = 0;
let btnRunInterval = 0;

const beforeSubmit = (ev) => {
  if (errorSnackTimeout) {
    clearTimeout(errorSnackTimeout);
    errorSnack?.classList?.remove?.('active');
  }
  if (messageSnackTimeout) {
    clearTimeout(messageSnackTimeout);
    messageSnack?.classList?.remove?.('active');
  }

  if (btnRunProgress) {
    let progress = 0;
    if (btnRunInterval) clearInterval(btnRunInterval);
    btnRunInterval = setInterval(() => {
      progress += 1;
      btnRunProgress.value = progress;
      if (progress >= 100) {
        clearInterval(btnRunInterval);
      }
    }, 20);
  }

  if (document.querySelector('.test-results')) {
    document.querySelector('.test-results').style.opacity = 0;
  }
};

function docReady(fn) {
    if (document.readyState === "complete" || document.readyState === "interactive") {
        setTimeout(fn, 1);
    } else {
        document.addEventListener("DOMContentLoaded", fn);
    }
}

docReady(() => {
  document.body.addEventListener('htmx:oob-after-swap', function(evt) {
    if (document.querySelector('.test-results')) {
      document.querySelector('.test-results').style.opacity = 1;
    }
    if (evt.target === errorSnack) {
      errorSnackTimeout = setTimeout(() => {
        errorSnack?.classList?.remove?.('active');
      }, 8000);
    }
    if (evt.target == messageSnack) {
      messageSnackTimeout = setTimeout(() => {
        messageSnack?.classList?.remove?.('active');
      }, 5000);
    }
  });

  function networkError() {
    if (errorSnack) {
      errorSnack.innerText = 'Error! You may have timed out.';
      errorSnack.classList.add('active');
      if (errorSnackTimeout) {
        clearTimeout(errorSnackTimeout);
      }
      errorSnackTimeout = setTimeout(() => {
        errorSnack?.classList?.remove?.('active');
      }, 8000);
    }
  }

  document.body.addEventListener('htmx:sendError', function() {
    networkError();
  });

  document.body.addEventListener('htmx:responseError', function() {
    networkError();
  });

  document.body.addEventListener('challengePassed', function() {
    confetti();
  });
});