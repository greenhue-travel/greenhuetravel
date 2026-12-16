// www.greenhuetravel.com 으로 들어온 모든 요청을 대표 주소(https://greenhuetravel.com)로 301 이동.
// 경로와 쿼리스트링은 그대로 유지한다. 다른 주소는 손대지 않고 그대로 통과.
export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (url.hostname === 'www.greenhuetravel.com') {
    url.hostname = 'greenhuetravel.com';
    url.protocol = 'https:';
    url.port = '';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
