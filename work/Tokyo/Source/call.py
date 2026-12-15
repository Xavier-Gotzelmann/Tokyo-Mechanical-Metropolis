"""Minimal MCP client. Example: python call.py shot '{"plate":"bay","frames":"1,50"}'"""
import asyncio,os,sys,json
from pathlib import Path
from mcp import ClientSession,StdioServerParameters,stdio_client
async def call(tool,arguments):
    params=StdioServerParameters(command=sys.executable,args=[str(Path(__file__).with_name('studio_mcp.py'))],env=dict(os.environ))
    async with stdio_client(params) as (reader,writer):
        async with ClientSession(reader,writer) as session:
            await session.initialize()
            if tool=='list':
                return [t.name for t in (await session.list_tools()).tools]
            result=await session.call_tool(tool,arguments)
            if getattr(result,'is_error',False):raise RuntimeError(result.content)
            return json.loads(result.content[0].text)
if __name__=='__main__':
    out=asyncio.run(call(sys.argv[1],json.loads(sys.argv[2]) if len(sys.argv)>2 else {}))
    print(json.dumps(out,ensure_ascii=False,indent=2))
    if isinstance(out,dict) and out.get('exit'):sys.exit(1)
