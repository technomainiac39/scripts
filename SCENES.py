from scene import Scene, Menu, Credits
import globals as G

CreditsScene = Credits(G.window)
WinScene = Menu(G.window, "win", [CreditsScene])
LoseScene = Menu(G.window, "lose")

Level1 = Scene(G.window)


OptionsMenu = Menu(G.window, "options")
StartMenu = Menu(G.window, "main menu", [Level1, OptionsMenu])
