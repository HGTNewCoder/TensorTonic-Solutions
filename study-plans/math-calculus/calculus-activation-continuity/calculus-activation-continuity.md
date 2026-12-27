# One-Sided Slopes of Activation Functions

Two activation curves can pass through the same point without having the same slope there. During backpropagation the slope determines how a change in the input affects the output. A corner makes that sensitivity depend on the direction of approach.

## A continuous curve can still have a corner

Continuity at $x$ means that approaching from either side takes the function value toward $f(x)$. Differentiability also requires that the slopes from both sides approach the same finite number.

Take $f(x)=2|x|$. At the origin the function is continuous. At $-0.1$ and $0.1$ its value is $0.2$, while at zero it is zero. Moving from left to right, the first interval drops by $0.2$ over a width of $0.1$ and the second rises by the same amount. Their slopes are $-2$ and $2$.

A single line joining the two outer points would have slope zero. It would hide the corner completely.

## How the activations meet at zero

ReLU has a flat negative branch and a rising positive branch. Leaky ReLU tilts the negative branch slightly, so negative inputs still influence the output. Both branches meet at zero in each function. Compare their slopes to decide whether the join is smooth.

The tanh approximation to GELU combines a polynomial, a smooth hyperbolic tangent and multiplication. Each operation is differentiable at every finite input. Its slope can change rapidly without ever jumping.

## What a finite probe measures

The width $h$ determines how much of the curve each segment samples. For a smooth function with enough derivatives, the right slope minus the left slope is approximately $h f''(x)$, where $f''(x)$ measures curvature. For example, the slopes of $x^2$ around zero are $-h$ and $h$. Their gap shrinks with $h$, even though it is nonzero at every finite width.

A tolerance allows for both curvature and rounding. If a segment straddles a corner, its slope blends two branches. A numerical flag therefore describes what the probes detected at that resolution. It cannot prove that a mathematical corner occurs exactly at the sampled point.