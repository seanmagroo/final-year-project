import { useState } from 'react'

function Chat() {

    const [question, setQuestion] = useState('')
    const [answer, setAnswer] = useState('')

    async function sendQuestion() {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ question: question })
        })

        const data = await response.json()
        setAnswer(data.answer)
    }

    return(
        <div>
            <h2>AI Assistant</h2>

            <input
                type="text"
                placeholder="Ask a question..."
                value={question}
                onChange={event => setQuestion(event.target.value)}
            />

            <button onClick={sendQuestion}>
                Send
                <p>{answer}</p>
            </button>

        </div>
    )
}

export default Chat