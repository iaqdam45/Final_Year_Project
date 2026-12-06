# Tiny graph-building helper over MaterialEditingLibrary, for materials and material functions.
import unreal
MEL = unreal.MaterialEditingLibrary

class G:
    def __init__(self, owner):
        self.o = owner
        self.is_func = isinstance(owner, unreal.MaterialFunction)
        self.errors = []
        self.y = 0

    def n(self, cls, x=0, y=None, **props):
        if y is None:
            self.y += 40; y = self.y
        if self.is_func:
            e = MEL.create_material_expression_in_function(self.o, cls, x, y)
        else:
            e = MEL.create_material_expression(self.o, cls, x, y)
        for k, v in props.items():
            e.set_editor_property(k, v)
        return e

    @staticmethod
    def _t(v):
        if isinstance(v, tuple):
            return v
        return (v, "")

    def c(self, a, aout, b, bin):
        if isinstance(a, tuple):
            a, aout = a[0], a[1] if not aout else aout
        ok = MEL.connect_material_expressions(a, aout, b, bin)
        if not ok:
            self.errors.append("connect %s[%s] -> %s[%s]" % (a.get_class().get_name(), aout, b.get_class().get_name(), bin))
        return ok

    # ---- sources ----
    def const(self, v):
        return self.n(unreal.MaterialExpressionConstant, r=v)

    def const3(self, r, g, b):
        return self.n(unreal.MaterialExpressionConstant3Vector, constant=unreal.LinearColor(r, g, b, 1))

    def scalar(self, name, default, group="", prio=0):
        return self.n(unreal.MaterialExpressionScalarParameter, parameter_name=name, default_value=default, group=group, sort_priority=prio)

    def vector(self, name, rgba, group="", prio=0):
        return self.n(unreal.MaterialExpressionVectorParameter, parameter_name=name, default_value=unreal.LinearColor(*rgba), group=group, sort_priority=prio)

    def texobj_param(self, name, tex, sampler, group="", prio=0):
        return self.n(unreal.MaterialExpressionTextureObjectParameter, parameter_name=name, texture=tex, sampler_type=sampler, group=group, sort_priority=prio)

    def static_bool_param(self, name, default, group="", prio=0):
        return self.n(unreal.MaterialExpressionStaticBoolParameter, parameter_name=name, default_value=default, group=group, sort_priority=prio)

    def tex_sample(self, texobj, texout, uv, uvout, sampler):
        t = self.n(unreal.MaterialExpressionTextureSample, sampler_type=sampler,
                   sampler_source=unreal.SamplerSourceMode.SSM_WRAP_WORLD_GROUP_SETTINGS)
        self.c(texobj, texout, t, "Tex")
        if uv is not None:
            self.c(uv, uvout, t, "UVs")
        return t

    # ---- math (each arg is (node, outname) or a float) ----
    def _bin(self, cls, a, b):
        e = self.n(cls)
        for pin, v, const in (("A", a, "const_a"), ("B", b, "const_b")):
            if isinstance(v, (int, float)):
                e.set_editor_property(const, float(v))
            else:
                v = self._t(v)
                self.c(v[0], v[1], e, pin)
        return e

    def mul(self, a, b): return (self._bin(unreal.MaterialExpressionMultiply, a, b), "")
    def add(self, a, b): return (self._bin(unreal.MaterialExpressionAdd, a, b), "")
    def sub(self, a, b): return (self._bin(unreal.MaterialExpressionSubtract, a, b), "")
    def div(self, a, b): return (self._bin(unreal.MaterialExpressionDivide, a, b), "")

    def lerp(self, a, b, t):
        e = self.n(unreal.MaterialExpressionLinearInterpolate)
        for pin, v, const in (("A", a, "const_a"), ("B", b, "const_b"), ("Alpha", t, "const_alpha")):
            if isinstance(v, (int, float)):
                e.set_editor_property(const, float(v))
            else:
                v = self._t(v)
                self.c(v[0], v[1], e, pin)
        return (e, "")

    def un(self, cls, src, **props):
        e = self.n(cls, **props)
        src = self._t(src)
        self.c(src[0], src[1], e, "")
        return (e, "")

    def sat(self, a): return self.un(unreal.MaterialExpressionSaturate, a)
    def absn(self, a): return self.un(unreal.MaterialExpressionAbs, a)
    def one_minus(self, a): return self.un(unreal.MaterialExpressionOneMinus, a)
    def cos_deg(self, a): return self.un(unreal.MaterialExpressionCosine, a, period=360.0)

    def mask(self, a, r=False, g=False, b=False, al=False):
        return self.un(unreal.MaterialExpressionComponentMask, a, r=r, g=g, b=b, a=al)

    def append(self, a, b):
        e = self.n(unreal.MaterialExpressionAppendVector)
        a, b = self._t(a), self._t(b)
        self.c(a[0], a[1], e, "A"); self.c(b[0], b[1], e, "B")
        return (e, "")

    def dot(self, a, b):
        e = self.n(unreal.MaterialExpressionDotProduct)
        a, b = self._t(a), self._t(b)
        self.c(a[0], a[1], e, "A"); self.c(b[0], b[1], e, "B")
        return (e, "")

    def power(self, a, exp_node_or_float):
        e = self.n(unreal.MaterialExpressionPower)
        names = [str(x) for x in MEL.get_material_expression_input_names(e)]
        a = self._t(a)
        self.c(a[0], a[1], e, names[0])
        if isinstance(exp_node_or_float, (int, float)):
            e.set_editor_property("const_exponent", float(exp_node_or_float))
        else:
            x = self._t(exp_node_or_float)
            self.c(x[0], x[1], e, names[1])
        return (e, "")

    def static_switch(self, t, f, value):
        e = self.n(unreal.MaterialExpressionStaticSwitch)
        t, f, value = self._t(t), self._t(f), self._t(value)
        self.c(t[0], t[1], e, "True"); self.c(f[0], f[1], e, "False"); self.c(value[0], value[1], e, "Value")
        return (e, "")

    # ---- function IO ----
    def f_in(self, name, itype, prio, preview=None, preview_value=None):
        e = self.n(unreal.MaterialExpressionFunctionInput, input_name=name, input_type=itype, sort_priority=prio)
        if preview_value is not None:
            pv = preview_value
            if isinstance(preview_value, tuple):
                pv = unreal.Vector4f()
                for k, val in zip(("x", "y", "z", "w"), preview_value):
                    pv.set_editor_property(k, float(val))
            e.set_editor_property("preview_value", pv)
            e.set_editor_property("use_preview_value_as_default", True)
        if preview is not None:
            preview = self._t(preview)
            self.c(preview[0], preview[1], e, "Preview")
        return (e, "")

    def f_out(self, name, src, prio):
        e = self.n(unreal.MaterialExpressionFunctionOutput, output_name=name, sort_priority=prio)
        src = self._t(src)
        self.c(src[0], src[1], e, "")
        return e

    def call(self, func, inputs):
        e = self.n(unreal.MaterialExpressionMaterialFunctionCall)
        e.set_editor_property("material_function", func)
        for pin, src in inputs.items():
            src = self._t(src)
            self.c(src[0], src[1], e, pin)
        return e
