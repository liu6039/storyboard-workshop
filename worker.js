// Cloudflare Worker 转发层：解决浏览器直连 OpenCSG 网关的 CORS 拦截。
// 只透传请求体与 Authorization 头，不保存、不记录 API Key。
// 部署后在原型地址后加 ?api=https://你的worker域名 即可（页面会请求 <worker>/api/chat）。

const UPSTREAM = 'https://opencsg.com/aigateway/v1/chat/completions';

const corsHeaders = {
  'Access-Control-Allow-Origin': 'https://liu6039.github.io',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization',
};

export default {
  async fetch(request) {
    if (request.method === 'OPTIONS') {
      return new Response(null, { status: 204, headers: corsHeaders });
    }
    const url = new URL(request.url);
    if (request.method !== 'POST' || url.pathname !== '/api/chat') {
      return new Response('Not Found', { status: 404, headers: corsHeaders });
    }
    const auth = request.headers.get('Authorization') || '';
    const upstream = await fetch(UPSTREAM, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': auth,
      },
      body: await request.text(),
    });
    const body = await upstream.text();
    return new Response(body, {
      status: upstream.status,
      headers: { 'Content-Type': 'application/json', ...corsHeaders },
    });
  },
};
