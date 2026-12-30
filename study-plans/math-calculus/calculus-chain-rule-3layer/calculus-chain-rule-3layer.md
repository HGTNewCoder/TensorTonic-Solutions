# Chain Rule Through a 3-Layer Network

The first weight in a network affects the output through every layer that follows it. The chain rule measures this influence by breaking the path into small changes. Each local slope tells us how much of the preceding change reaches the next point.

## What each factor measures

Let $x$ be the fixed input, $w_i$ the weight in layer $i$, $z_i$ the weighted input to its sigmoid and $a_i=\sigma(z_i)$ the activation. The last activation is the network output $y$.

A tiny change in $w_1$ changes $z_1=w_1x$ in proportion to $x$. At later layers the weights stay fixed. A change arriving from the preceding activation is scaled by the weight of the layer it enters. This distinction explains why the first multiplication contributes a different kind of factor.

Each sigmoid then scales a change in its weighted input by the local slope $a_i(1-a_i)$. The slope depends on where the forward pass placed that layer on its curve.

## Following one small change

Consider an intermediate activation that increases by $0.002$. If the next weight is $-3$, the next weighted input decreases by $0.006$. Suppose the next sigmoid originally produced $0.8$. Its slope there is $0.8(0.2)=0.16$, so its output changes by approximately

$$
0.16(-0.006)=-0.00096.
$$

The weight reversed the direction of the change, while the sigmoid reduced its size. Repeating this reasoning along a single path multiplies the local factors. A sigmoid slope never exceeds $1/4$, so repeated sigmoids can strongly attenuate a gradient. Large weights can partly offset that effect or push an activation into a flatter region.

## Checking the entire path

A central difference compares the final outputs on opposite sides of the original weight. If the two weights are $w_1-h$ and $w_1+h$, their separation is $2h$. The input and other weights stay fixed, but downstream activations respond to the perturbation.

This check estimates the sensitivity of the whole network independently of the local factors. Small discrepancies arise because the interval has finite width and subtracting nearly identical outputs loses precision. A zero input offers a useful sanity check. Changing the first weight then leaves the first weighted input unchanged.