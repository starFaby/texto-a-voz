from gtts import gTTS
import playsound
def onGetAudioVoz(text):
    tts = gTTS(text=text, lang='es')
    filename = 'guion.mp3'
    tts.save(filename)
    playsound.playsound(filename)

text = """
¡Hola! ¿Qué tal? Soy Saraí, tu asistente legal. Si necesitas orientación en temas jurídicos,
estoy aquí para apoyarte. Fui diseñada por un programador con el propósito de brindar ayuda a 
quienes lo requieran.Actualmente, represento a la Dra. Luz Estrella, abogada independiente 
egresada de la facultad de derecho. Puedes explorar toda la plataforma y, si no encuentras lo 
que necesitas, escríbeme un mensaje con tu correo electrónico (ubicado en la esquina inferior derecha del sitio)
para responderte a la brevedad.Próximamente, podrás interactuar conmigo de manera más dinámica e incluso verme.
¡Cuídate mucho y que tengas un excelente día!
"""


onGetAudioVoz(text)