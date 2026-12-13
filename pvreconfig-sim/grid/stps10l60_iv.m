function [i,g] = stps10l60_iv(v,tj)
%STPS10L60_IV  Forward current (A) and slope (A/V) at diode voltage v.
% ST DS1593 Rev 5 Fig. 7, maximum VF curves, sampled from vector plot.
% https://www.st.com/resource/en/datasheet/stps10l60.pdf#page=4
amp = [.1 .2 .5 1 2 3 4 5 6 8 10];
switch tj
    case 25
        vf = [.344 .363 .391 .416 .449 .473 .494 .514 .531 .567 .600];
    case 125
        vf = [.173 .199 .238 .274 .323 .362 .396 .428 .458 .513 .560];
    otherwise
        error('Only the two maximum VF curves at 25 and 125 C are supported');
end
% Interpolate log(I) vs VF. Extend the low end smoothly down to I(0)=0,
% ignore reverse leakage, and continue the high end with a linear tangent
% during Newton iterations. Check the final current stays below 10 A.
q = max(0,min(v,vf(end)));
slope = diff(log(amp))./diff(vf);
ix = discretize(q,[-Inf vf(2:end-1) Inf]);
b = reshape(slope(ix),size(v));
i = reshape(amp(ix),size(v)).*exp(b.*(q-reshape(vf(ix),size(v))));
g = i.*b;
lo = v < vf(1);
offset = amp(1)*exp(-vf(1)*slope(1));
i(lo) = max(0,i(lo)-offset)*amp(1)/(amp(1)-offset);
g(lo) = g(lo)*amp(1)/(amp(1)-offset);
g(v<=0) = 0;
i = i + g.*max(v-vf(end),0);
end
