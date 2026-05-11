# Reinforcement Learning — Gymnasium Environment Exploration

Exploration and analysis of OpenAI Gymnasium environments as a preparation for reinforcement learning projects. Two classic RL environments are examined: CartPole-v1 and FrozenLake-v1.

## Environments

### CartPole-v1
- Deterministic environment where an agent balances a pole on a moving cart
- Continuous observation space (cart position, cart velocity, pole angle, pole angular velocity)
- Discrete action space: 2 actions (left, right)
- Continuing task — no terminal state unless step limit is removed

### FrozenLake-v1
- Stochastic environment where an agent navigates a slippery frozen lake to reach a goal
- Discrete observation space based on grid position
- Discrete action space: 4 actions (left, right, up, down)
- Episodic task — ends when agent falls in a hole or reaches the goal
- Can be made deterministic with `is_slippery=False`

## What's Covered

- Gymnasium installation and setup
- Environment creation with `gymnasium.make()`
- Random action sampling with `env.action_space.sample()`
- Observation and reward structure analysis
- Configuration parameters for each environment

## Technologies

- Python
- Gymnasium

## Files

- `main.py` — FrozenLake-v1 random agent simulation
- `report.pdf` — Detailed environment analysis report

## Usage

```bash
pip install gymnasium pygame
python main.py
```