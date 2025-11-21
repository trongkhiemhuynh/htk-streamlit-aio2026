import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.title("Hello Streamlit!")

selected = st.sidebar.selectbox("Choose your favorite:", ["Vẽ đồ thị hàm số cơ bản", "So sánh hai hàm trên cùng biểu đồ", "Đồ thị hàm bậc 2", "Khảo sát bằng Slider", "Heatmap", "Streamlit Chat"])

if selected == "Vẽ đồ thị hàm số cơ bản":
	st.header("Vẽ đồ thị hàm số cơ bản")
	st.write("Nội dung về vẽ đồ thị hàm số cơ bản.")

	st.subheader("Khảo sát hàm số với slider")
	func = st.selectbox("Chọn hàm:", ["sin", "cos", "exp", "log"])
	x = np.linspace(-10, 10, 500)
	
	if func == "sin":
		y = np.sin(x) 
	elif func == "cos":
		y = np.cos(x) 
	elif func == "exp":
		y = np.exp(x) 
	else:
		x = np.linspace(0.1, 10, 500) # log cần x>0 
		y = np.log(x)
	
	fig, ax = plt.subplots()
	ax.plot(x, y)
	ax.grid(True)
	ax.set_title(f"Đồ thị hàm {func}(x)") 
	st.pyplot(fig)

	st.divider()
elif selected == "So sánh hai hàm trên cùng biểu đồ":
	st.header("So sánh hai hàm trên cùng biểu đồ")
	st.write("Nội dung về so sánh hai hàm trên cùng biểu đồ.")
	st.divider()
elif selected == "Đồ thị hàm bậc 2":
	st.header("Đồ thị hàm bậc 2")
	st.write("Nội dung về đồ thị hàm bậc 2.")
	st.divider()
elif selected == "Khảo sát bằng Slider":
	st.header("Khảo sát bằng Slider")
	st.write("Nội dung về khảo sát bằng Slider.")
	st.divider()
elif selected == "Heatmap":
	st.header("Heatmap")
	st.write("Nội dung về Heatmap.")
	
st.divider()

def main():
	pass
if __name__ == "__main__":
	main()



	
