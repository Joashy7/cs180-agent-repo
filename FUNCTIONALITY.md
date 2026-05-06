# Part A: Functionality

## Functionality A: Short Pitch Assessment (Audio to Text)

Input:
- Live audio recording of user pitch or presentation

Output:
- Audio to text conversion, text is shown to user

Success:
- Returns converted text on the results web page

Failure/Edge Cases:
- Unknown audio (unrelated to a pitch) -> return fallback like “Audio section does not sound like a pitch, therefore it is not assessed”

## Functionality B:  Short Pitch Assessment (Text  to Text)
Input:
- Free-text user pitch or presentation

Output:
- Parsed input text is shown to user (same text given to AI model in Functionality C)

Success:
- Returns parsed text on the results web page

Failure/Edge Cases:
- Unknown text (unrelated to a pitch) -> return fallback like “Text section is not related to a pitch, therefore it is not assessed”

## Functionality C: Pitch Revision using Gemini

Input: 
- Converted text from previous Functionaility A or B

Output: 
- Improved pitch or presentation text

Success: 
- Returns a text for the improved pitch or presensation on the results web page

Failure/Edge Cases: 
- Ran out of AI Tokens -> return fallback like “Out of tokens, suggest to use different AI model”


# Part B: Architecture Mapping

## Functionality A: Short Pitch Assessment (Audio to Text)
Interface: Recording live voice user audio, display audio to text conversion

Engine: Provide audio input to ElevenLabs model for audio to text conversion

Storage: Stores raw .mp3 file from user, Stores converted text output as a .txt file

## Functionality B:  Short Pitch Assessment (Text  to Text)
Interface: Collect text input of user, display parsed user text (same text given to model)

Engine: None, as text to text doesn’t require conversion

Storage: Store text output as a .txt file

## Functionality C: Pitch Revision using Gemini
Interface: Collect user input (after conversion if necessary), display improved pitch text

Engine: Provide text input to Gemini model to change and improve

Storage: Store new and improved text output as a .txt file

# Part C: Interface Contracts

## Functionality A: Short Pitch Assessment (Audio to Text)
`Interface -> Engine`

- Function(s): Shows user the ability to start recording and gathers information to convert to text, calls ElevenLabs API to handle conversion

- Input payload: get_audio_response(file: recorded.mp3) -> API Call ElevenLabs

- Return payload/status: {"status": "Success", "data": {"answer": (Converted audio to text file)}}

- Failure statuses: {"status": "Analysis Failure", "message": "Message failed to analyze."}

`Engine -> Storage`

- Function(s): Utilizes the .mp3 file gathered and converted audio to text to store on local device

- Input payload:
  - save_text(member_data: member_record) -> local save
  - save_audio(member_data: member_record) -> local save
  
- Return payload/status:  {"status": "success", "id": (filename.mp3)}, {"status": "success", "id": (filename.txt)}

- Failure statuses:  {"status": "Insufficient Storage", "message": "File too large for remaining disk space"}}

## Functionality B:  Short Pitch Assessment (Text  to Text)
`Interface -> Engine`

- Function(s): Retrieves user pitch text, and converts to a parsed message via Gemini API

- Input payload: get_text_response(file: message.txt) -> API Call Gemini

- Return payload/status: {"status": "Success", "data": {"answer": (Converted text to parsed text file)}}

- Failure statuses: {"status": "Analysis Failure", "message": "Message failed to analyze."}

`Engine -> Storage`

- Function(s): Utilizes the .txt file gathered and parses text back to a store on local device as a .txt with fixed errors or typos

- Input payload: save_text(member_data: member_record) -> local save

- Return payload/status: {"status": "success", "id": (filename.txt)}

- Failure statuses: {"status": "Insufficient Storage", "message": "File too large for remaining disk space"}}

## Functionality C: Pitch Revision using Gemini
`Interface -> Engine`

- Function(s): Gathers the text output from Functionality A & B to call Gemini API and converts the text to an improved version based on certain parameters

- Input payload: optimize_pitch(file: message.txt) -> API Call Gemini

- Return payload/status: {"status": "Success", "data": {"answer": (Converted text to improved text file)}}

- Failure statuses: {"status": "Error in Model", "message": "Failed to receive information from model.."}

`Engine -> Storage`

- Function(s): Utilizes the improved .txt file gathered from the model to store on local device as .txt

- Input payload: save_improved_text(member_data: member_record) -> response_payload

- Return payload/status: {"status": "success", "id": (filename.txt)}

- Failure statuses: {"status": "Insufficient Storage", "message": "File too large for remaining disk space"}}