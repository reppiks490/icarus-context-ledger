"""Static join checker for the two source-pinned MFFU constructor seams.

This only parses normalized source excerpts. It never constructs a bridge, starts
NinjaTrader, opens an account, or proves cross-file behavioral compatibility.
"""
import ast


class MergeContractError(ValueError):
    pass


def inspect_join(server,bridge):
    try:
        func_body=ast.parse(bridge['signature']+'\n    pass\n').body
        assign_body=ast.parse(server['call']).body
        if len(func_body)!=1 or len(assign_body)!=1:
            raise MergeContractError('multiple statements are outside seam contract')
        func=func_body[0]
        assign=assign_body[0]
        if (not isinstance(func,ast.FunctionDef) or func.name!='__init__' or
            func.args.vararg or func.args.kwarg or not isinstance(assign,ast.Assign) or
            len(assign.targets)!=1 or not isinstance(assign.targets[0],ast.Name) or
            assign.targets[0].id!='mffu_bridge' or not isinstance(assign.value,ast.Call) or
            not isinstance(assign.value.func,ast.Name) or assign.value.func.id!='MffuBridge' or
            assign.value.args or any(k.arg is None for k in assign.value.keywords)):
            raise MergeContractError('unsupported or ambiguous constructor seam')
        call=assign.value
        if len(call.keywords)!=len({k.arg for k in call.keywords}):
            raise MergeContractError('duplicate keyword')
        allowed={x.arg for x in func.args.kwonlyargs} | {x.arg for x in func.args.args if x.arg!='self'}
        expected={'MffuCommandJournal':'journal_path','ReadbackJournal':'readback_root'}.get(bridge['journal'])
        if expected is None or expected not in allowed:
            raise MergeContractError('missing named persistence boundary')
        arguments={k.arg:k.value for k in call.keywords}
        unsupported=sorted(set(arguments)-allowed)
        required={a.arg for a,d in zip(func.args.kwonlyargs,func.args.kw_defaults) if d is None}
        positional=func.args.args
        required.update(a.arg for a in positional[:len(positional)-len(func.args.defaults)] if a.arg!='self')
        missing=sorted(required-set(arguments))
        persistence=expected in arguments and not (isinstance(arguments[expected],ast.Constant) and not arguments[expected].value)
        response=bridge.get('command_contract')
        blocked=(type(response) is dict and type(response.get('commands')) is list and not response['commands'] and
                 response.get('execution_authorized') is False and response.get('orders_blocked') is True)
        return {'keyword_compatible':not unsupported and not missing,'unsupported_keywords':unsupported,
                'missing_required_keywords':missing,
                'persistence_wired':persistence and not unsupported and not missing,'commands_blocked_in_excerpt':blocked,
                'execution_authorized':False,'native_qualification':False}
    except (KeyError,IndexError,SyntaxError,TypeError) as exc:
        raise MergeContractError('invalid source seam') from exc
