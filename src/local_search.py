'''
INITIALIZE p, t0, L0;
h := 0;
r := 0;
repeat
for l := 1 to Lh do
begin
if r < β then
begin
if δ > random[0, 1) then
GENERATE RANDOM p
0 ∈ Nreselect(p)
else
GENERATE p
0 ∈ Nreselect(p) BY VOTING;
if f(p
0
) ≤ f(p) or exp(
f(p)−f(p
0
)
t
) > random[0, 1)
then p := p
0
;
r := r + 1
end
else begin
p := NDR(p, γ);
r := 0
end
end;
h := h + 1;
CALCULATE LENGTH Lh;
CALCULATE CONTROL th
until STOP CRITERION
'''

