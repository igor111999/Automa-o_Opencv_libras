import cv2
import mediapipe as mp
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import pickle

# Inicializa o MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

# Carrega o modelo treinado (ou cria um novo)
try:
    with open("modelo_libras.pkl", "rb") as f:
        model = pickle.load(f)
    print("✅ Modelo carregado com sucesso!")
except:
    print("⚠️ Nenhum modelo encontrado, será necessário treinar um novo.")
    model = KNeighborsClassifier(n_neighbors=3)
    X_train, y_train = [], []

# Função para extrair características da mão
def extrair_pontos(resultados):
    if resultados.multi_hand_landmarks:
        pontos = []
        for lm in resultados.multi_hand_landmarks[0].landmark:
            pontos.extend([lm.x, lm.y])
        return np.array(pontos)
    return None

# Captura da câmera
cap = cv2.VideoCapture(0)
modo_treinamento = False
rotulo_atual = ""

print("Pressione 't' para alternar modo de treino, 's' para salvar modelo, 'q' para sair.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultados = hands.process(rgb)

    if resultados.multi_hand_landmarks:
        for hand_landmarks in resultados.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

        pontos = extrair_pontos(resultados)
        if pontos is not None:
            if modo_treinamento and rotulo_atual:
                X_train.append(pontos)
                y_train.append(rotulo_atual)
                cv2.putText(frame, f"Treinando: {rotulo_atual}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            elif hasattr(model, 'predict'):
                pred = model.predict([pontos])[0]
                cv2.putText(frame, f"Letra: {pred}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.imshow("Reconhecimento de Libras", frame)
    tecla = cv2.waitKey(1) & 0xFF

    if tecla == ord('q'):
        break
    elif tecla == ord('t'):
        modo_treinamento = not modo_treinamento
        print("🔁 Modo de treino:", modo_treinamento)
    elif tecla == ord('s') and len(X_train) > 0:
        model.fit(X_train, y_train)
        with open("modelo_libras.pkl", "wb") as f:
            pickle.dump(model, f)
        print("💾 Modelo salvo!")

    elif tecla >= ord('a') and tecla <= ord('z'):
        rotulo_atual = chr(tecla)
        print("Letra atual:", rotulo_atual)

cap.release()
cv2.destroyAllWindows()
