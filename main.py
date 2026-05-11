import gymnasium as gym
import time

env = gym.make("FrozenLake-v1", render_mode="human", is_slippery=True) 

observation, info = env.reset()

for _ in range(100):
    action = env.action_space.sample()  
    observation, reward, terminated, truncated, info = env.step(action)

    if terminated or truncated:
        observation, info = env.reset()

    time.sleep(0.5)  

env.close()
