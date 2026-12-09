import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML

t = np.linspace(0, 0.00022, 50)

q = 25.51*(np.e**(-2*(10**4)*t))*np.cos(9.8*(10**4)*t-0.201)
a = 25.51*(np.e**(-2*(10**4)*t))


fig, ax = plt.subplots()
ax.set_title("Задача 13")

ax.set_xlim(0, 220)
ax.set_xlabel("Время, мкс.")
ax.grid(True, linestyle='-', alpha=0.3)
ax.spines['bottom'].set_position('zero')
ax.spines['top'].set_color('none')
ax.spines['right'].set_color('none')
ax.axhline(0, color='black', lw=1)



# График смещения
line, = ax.plot([], [], lw=2)
dot, = ax.plot([], [], marker='o', ms=6)
ax.plot(t*(10**6), -a, ls='--', color='red')
ax.plot(t*(10**6), a, ls='--', color='red')
ax.set_ylim(-30, 30)
ax.set_ylabel("Заряд, нКл.")
text = ax.text(0.95, 0.95, '', transform=ax.transAxes, fontsize=11, ha='right', va='top', bbox=dict(facecolor='white', alpha=0.8))

def update(frame):
    n = frame+1

    line.set_data(t[:n]*(10**6), q[:n])
    dot.set_data([t[frame]]*(10**6), [q[frame]])
    text.set_text(f"t = {t[frame]*(10**6):.2f}, мкc. q = {q[frame]:.2f}, нКл.")
    
    
    return line, dot, text

ani = FuncAnimation(
    fig, 
    update, 
    frames=len(t), # Останавливаемся ровно на максимуме
    interval=30,         # Скорость (мс между кадрами)
    repeat=False,        # Отключаем бесконечный цикл
    blit=True
)

plt.close()
HTML(ani.to_jshtml())