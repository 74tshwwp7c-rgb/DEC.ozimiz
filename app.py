import streamlit as st

st.title("AI Scoring System for Subsidies")

# Ввод данных
summa = st.number_input("Сумма субсидии", 0)
normativ = st.number_input("Норматив", 0)
status = st.selectbox("Статус заявки", ["Исполнена", "Отозвана"])

#  статус
status_value = 1 if status == "Исполнена" else 0

# Кнопка
if st.button("Рассчитать"):
    
    # Простая формула
    score = (0.4 * summa) + (0.3 * normativ) + (0.3 * status_value * 100000)

    st.subheader(f"Score: {int(score)}")

    # Объяснение
    explanation = []

    if summa > 1000000:
        explanation.append("Высокая сумма субсидии")
    else:
        explanation.append("Низкая сумма")

    if status_value == 1:
        explanation.append("Заявка успешно выполнена")
    else:
        explanation.append("Заявка отозвана")

    st.write("Причины:")
    for e in explanation:
        st.write("-", e)