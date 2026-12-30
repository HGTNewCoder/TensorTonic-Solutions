# Subgradients for Non-Smooth Functions

A convex loss may have a sharp corner where the ordinary derivative does not exist. A **subgradient** gives a slope that still tells us something about the loss everywhere. This lets us work with absolute errors and penalties that encourage sparse weights.

## A line below the curve

For a convex function $f$, a number $g$ is a subgradient at $x$ if the line through the point with slope $g$ stays on or below the graph for every possible input $u$.

$$
f(u)\ge f(x)+g(u-x).
$$

At a smooth point only the tangent slope works. At a corner any slope between the left and right slopes works. For absolute value at zero, the two slopes are $-1$ and $1$. For ReLU at zero they are $0$ and $1$. Choosing zero in either interval gives a horizontal supporting line.

A horizontal line below the entire graph means that the current point is a global minimum. At a corner, other valid slopes may also exist at that same minimum.

## Combining a corner with a smooth term

Consider a different loss $F(u)=|u-2|+u^2/4$. The absolute term has its corner at $2$, where the smooth term has slope $u/2=1$. Adding that slope shifts the interval of subgradients from $[-1,1]$ to $[0,2]$.

Suppose the absolute term contributes zero at its corner. The total selected slope is then one. A step of size $0.2$ takes the weight from $2$ to $1.8$. The loss rises from $1$ to $0.2+0.81=1.01$. A valid subgradient step can increase the loss, even at a minimum. The distinction between a selected slope and the whole interval explains this behavior.

## How step size affects the path

A fixed learning rate can cause repeated crossings of a corner. In a smooth region the same rate may steadily shrink the distance to a minimum. Each move depends on the current weight, so a change of branch can alter every subsequent step.

Some convergence results for convex problems with bounded subgradients require positive step sizes $\eta_t$ whose sum diverges while the sum of their squares stays finite. For $c>0$ and steps numbered from $t=1$, the schedule $c/t$ has both properties. The schedule $c/\sqrt{t}$ has squares $c^2/t$, whose sum diverges. It can be useful under other analyses, but it fails this particular condition.