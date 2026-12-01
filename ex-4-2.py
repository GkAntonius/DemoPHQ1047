import numpy as np
import matplotlib.pyplot as plt

def generate_serpinsky(N=1000):
    rng = np.random.default_rng()

    # Create empty list for the points
    all_points = []
    
    # The three summits of the triangle
    v1 = np.array([0.0, 0.0])
    v2 = np.array([1.0, 0.0])
    v3 = np.array([0.5, np.sqrt(3) / 2])
    
    # Select initial vector
    r = rng.choice([v1,v2,v3])
    for i in range(N):
        v = rng.choice([v1,v2,v3])
        r = 0.5 * (r + v)
        all_points.append(r)
    
    # Convert to array
    all_points = np.array(all_points)
    return all_points

points = generate_serpinsky(N=2000)
x, y = points.transpose()

fig, ax = plt.subplots()

ax.scatter(x, y, s=0.5)
ax.set_xlim(-0.1, 1.1)
ax.set_ylim(-0.1, 1.1)
fig.savefig('serpinsky.png')
plt.show()
