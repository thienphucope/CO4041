function x = pv_window_4x4(t, v, i, interval)
%PV_WINDOW_4X4  Reference from simultaneous, deskewed PV voltage/current.
% Times in seconds, voltage in V, current in A (positive out of array).
% Pass [start stop] at equivalent PWM edges, or omit for the whole record.
% Supports nonuniform sample spacing. Does not infer edges or fix aliasing.
validateattributes(t,{'numeric'},{'real','vector','finite','increasing','nonempty'});
validateattributes(v,{'numeric'},{'real','vector','finite','numel',numel(t)});
validateattributes(i,{'numeric'},{'real','vector','finite','numel',numel(t)});
t=double(t(:)); v=double(v(:)); i=double(i(:));
if nargin<4, interval=[t(1),t(end)]; end
validateattributes(interval,{'numeric'},{'real','vector','finite','numel',2,'increasing'});
a=double(interval(1)); b=double(interval(2));
assert(a>=t(1) && b<=t(end),'Requested interval is outside the capture');
u=[a;t(t>a & t<b);b];
% Integrate the instantaneous power trace, interpolating at the boundaries.
y=interp1(t,[v,i,v.*i,i.^2],u,'linear');
integrals=trapz(u,y);
m=integrals/(b-a);
x=struct('duration_s',b-a,'energy_J',integrals(3),'power_W',m(3), ...
    'mean_V',m(1),'mean_A',m(2),'rms_A',sqrt(m(4)), ...
    'product_of_means_W',m(1)*m(2),'max_gap_s',max(diff(u)));
end
