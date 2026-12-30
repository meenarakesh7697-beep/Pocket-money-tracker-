import streamlit as st

st.set_page_config(page_title="पॉकेट मनी ट्रैकर", page_icon="📊")
st.title("📊 पॉकेट मनी ट्रैकर")

budget = st.number_input(
    "अपनी कुल पॉकेट-मनी लिखें (₹):", min_value=0, step=10
)

expenses_text = st.text_area(
    "रोज़ के खर्चे लिखें (हर खर्च नई लाइन में):",
    placeholder="50\n20\n15",
)

if st.button("हिसाब देखें"):
  lines = [
      line.strip() for line in expenses_text.splitlines() if line.strip()
  ]
  expense_list = []
  invalid_lines = []

  for line in lines:
    try:
      expense_list.append(int(line))
    except ValueError:
      invalid_lines.append(line)

  if invalid_lines:
    st.warning(
        f"इन लाइनों को नंबर नहीं माना गया: {', '.join(invalid_lines)}"
    )

  total_expense = sum(expense_list)
  remaining = budget - total_expense

  st.success(f"कुल खर्च: ₹{total_expense}")
  if remaining >= 0:
    st.info(f"बचा हुआ पैसा: ₹{remaining}")
  else:
    st.error(f"बजट से ज़्यादा खर्च हो गया: ₹{abs(remaining)}")
