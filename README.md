# 🎮 Nim Game

A modern desktop implementation of the classic **Nim** strategy game built with **Python** and **Tkinter**.

Play against an intelligent computer, challenge a friend locally, or watch two AI players compete while learning the winning strategy.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## ✨ Features

- 🎮 Three game modes
  - Player vs Computer
  - Player vs Player
  - Computer vs Computer (educational mode)
- 🧠 Optimal AI using the **Nim-Sum** strategy
- 🎨 Modern dark blue interface
- ⚡ Smooth stick-removal animations
- 🖱️ Mouse-driven gameplay
- ⌨️ Keyboard shortcuts
- 📦 Standalone Windows executable available
- 🔗 Built-in social media links

---

## 📷 Screenshot

![Menu](assets/screenshots/menu.png)
![Player vs Computer](assets/screenshots/pvc.png)
![Player vs Player](assets/screenshots/pvp.png)
![Computer vs Computer](assets/screenshots/cvc.png)


```
assets/screenshots/menu.png
assets/screenshots/game.png
```

---

## 🎯 Rules

There are **three rows** of sticks.

On your turn:

- Choose **one row**
- Remove **one or more sticks** from that row
- You **cannot** remove sticks from multiple rows

The player who removes **the last stick wins.**

---

## 🤖 AI

The computer uses the mathematical **Nim-Sum algorithm**, which plays perfectly whenever a winning move exists.

If no winning move exists, it makes a random legal move.

---

## 🎮 Game Modes

### Player vs Computer

Challenge the AI.

The AI plays optimally, making it difficult to beat unless it starts from a losing position.

---

### Player vs Player

Play locally with another person on the same computer.

---

### Computer vs Computer

Watch two optimal AIs play against each other slowly.

This mode is useful for learning the game's strategy.

---

# 📥 Download

The easiest way to play is to download the latest Windows executable.

➡ **Downloads are available in the GitHub Releases page**

https://github.com/arsalan-jafarnezhad/python-nim-game/releases

No Python installation is required.

---

# 🐍 Running from Source

## Requirements

- Python 3.10+

Optional:

- Pillow (recommended for better icon rendering)

Install Pillow:

```bash
pip install pillow
```

Clone the repository:

```bash
git clone https://github.com/arsalan-jafarnezhad/python-nim-game.git
```

Go into the project:

```bash
cd python-nim-game
```

Run:

```bash
python main.py
```

---

# 📁 Project Structure

```
python-nim-game/
│
├── assets/
│   └── images/
│       ├── github.png
│       ├── telegram.png
│       ├── linkedin.png
│       └── icon.ico
│
├── main.py
├── README.md
└── LICENSE
```

---

# ⌨️ Keyboard Shortcuts

| Key | Action |
|------|--------|
| Esc | Return to menu |
| B | Return to menu |

---

# 🎨 Theme

The application uses a custom modern theme featuring:

- Dark background
- Dark blue accent colors
- Smooth hover effects
- Animated gameplay
- Minimalistic interface

---

# 📦 Building the Executable

This project is compatible with **PyInstaller**.

Example:

```bash
pyinstaller ^
--onefile ^
--windowed ^
--icon assets/images/icon.ico ^
--add-data "assets;assets" ^
main.py
```

---

# 🧠 How the AI Works

The AI is based on the classic **Nim-Sum** algorithm.

It computes:

```
row1 XOR row2 XOR row3
```

If the Nim-Sum is:

- **0** → No guaranteed winning move exists.
- **Non-zero** → The AI transforms the board into a winning position.

This strategy is mathematically proven to be optimal.

---

# 🛠 Technologies

- Python
- Tkinter
- Pillow (optional)
- PyInstaller

---

# 🌐 Social

GitHub

https://github.com/arsalan-jafarnezhad

Telegram

https://t.me/axiomlite

LinkedIn

https://linkedin.com/in/arsalan-jafarnehzad

---

# 🤝 Contributing

Contributions are welcome.

Feel free to:

- Report bugs
- Suggest improvements
- Open Pull Requests
- Improve documentation

---

# ⭐ Support

If you enjoyed this project, consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future development.

---

# 📄 License

This project is licensed under the MIT License.

See the `LICENSE` file for details.