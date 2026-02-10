function chatOnSubmit(form, event) {
    const chatHistoryParam = JSON5.parse(event.detail.requestConfig.parameters.get('chatHistory'));
    event.detail.requestConfig.parameters.set('chatHistory', JSON.stringify(chatHistoryParam));

    const span = document.createElement('span');
    span.classList.add('primary');
    span.innerText = form.message.value;
    const div = document.createElement('div');
    div.innerHTML = `<p>${span.outerHTML}</p>`;
    chatHistory.insertBefore(div, chatSpinner);
    chatHistory.scrollTo(0, chatHistory.scrollHeight);

    form.message.value = '';
    form.message.disabled = true;
}