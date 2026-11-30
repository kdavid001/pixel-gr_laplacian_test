# TODO: Switch to auto here:

from g_env import SimpleEnv
from minigrid.manual_control import ManualControl

def main():
    env = SimpleEnv(render_mode="human")

    # enable manual control for testing
    manual_control = ManualControl(env, seed=42)
    manual_control.start()


if __name__ == "__main__":
    main()