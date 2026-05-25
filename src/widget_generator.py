def generate_widget_js(client_id: str, backend_url: str) -> str:
    return f"""
(function() {{
    const clientId = '{client_id}';
    const backendUrl = '{backend_url}';

    // Create widget container
    const widget = document.createElement('div');
    widget.id = 'chatbot-widget-' + clientId;
    widget.style.position = 'fixed';
    widget.style.bottom = '20px';
    widget.style.right = '20px';
    widget.style.width = '300px';
    widget.style.height = '400px';
    widget.style.backgroundColor = 'white';
    widget.style.border = '1px solid #ccc';
    widget.style.borderRadius = '10px';
    widget.style.boxShadow = '0 0 10px rgba(0,0,0,0.1)';
    widget.style.display = 'flex';
    widget.style.flexDirection = 'column';
    widget.style.zIndex = '9999';
    widget.style.fontFamily = 'Arial, sans-serif';

    // Header
    const header = document.createElement('div');
    header.style.padding = '10px';
    header.style.backgroundColor = '#007bff';
    header.style.color = 'white';
    header.style.borderTopLeftRadius = '10px';
    header.style.borderTopRightRadius = '10px';
    header.innerText = 'Chatbot';
    widget.appendChild(header);

    // Messages area
    const messages = document.createElement('div');
    messages.style.flex = '1';
    messages.style.padding = '10px';
    messages.style.overflowY = 'auto';
    widget.appendChild(messages);

    // Input area
    const inputContainer = document.createElement('div');
    inputContainer.style.display = 'flex';
    inputContainer.style.padding = '10px';
    inputContainer.style.borderTop = '1px solid #ccc';

    const input = document.createElement('input');
    input.type = 'text';
    input.style.flex = '1';
    input.style.padding = '5px';
    input.placeholder = 'Type a message...';

    const button = document.createElement('button');
    button.innerText = 'Send';
    button.style.marginLeft = '5px';
    button.style.padding = '5px 10px';
    button.style.backgroundColor = '#007bff';
    button.style.color = 'white';
    button.style.border = 'none';
    button.style.cursor = 'pointer';

    inputContainer.appendChild(input);
    inputContainer.appendChild(button);
    widget.appendChild(inputContainer);

    document.body.appendChild(widget);

    // Functionality
    function appendMessage(text, sender) {{
        const msg = document.createElement('div');
        msg.style.marginBottom = '10px';
        msg.style.textAlign = sender === 'user' ? 'right' : 'left';

        const bubble = document.createElement('span');
        bubble.innerText = text;
        bubble.style.padding = '5px 10px';
        bubble.style.borderRadius = '10px';
        bubble.style.backgroundColor = sender === 'user' ? '#007bff' : '#f1f1f1';
        bubble.style.color = sender === 'user' ? 'white' : 'black';
        bubble.style.display = 'inline-block';
        bubble.style.maxWidth = '80%';

        msg.appendChild(bubble);
        messages.appendChild(msg);
        messages.scrollTop = messages.scrollHeight;
    }}

    button.onclick = async () => {{
        const text = input.value.trim();
        if (!text) return;

        appendMessage(text, 'user');
        input.value = '';

        try {{
            const response = await fetch(`${{backendUrl}}/clients/${{clientId}}/chat`, {{
                method: 'POST',
                headers: {{
                    'Content-Type': 'application/json'
                }},
                body: JSON.stringify({{ question: text }})
            }});
            const data = await response.json();

            if (data.answer) {{
                appendMessage(data.answer, 'bot');
            }} else {{
                appendMessage('Error processing request.', 'bot');
            }}
        }} catch (err) {{
            appendMessage('Connection error.', 'bot');
        }}
    }};

    input.onkeypress = (e) => {{
        if (e.key === 'Enter') button.onclick();
    }};
}})();
"""
