function dialogue(text,tone="neutral",consent=false,uncertain=false){
 if(!consent)tone="neutral";
 if(uncertain)return "Bazı ifadelerin anlamı belirsiz. Önce önerilen dönüşümü kontrol edin.";
 const t=String(text).toLocaleLowerCase("tr-TR").replace(/[.!?]/g,"").trim();
 let kind=/^(merhaba|selam)(,? nasılsın)?$/u.test(t)||/^nasılsın$/u.test(t)?"greeting":/^(ne yapıyorsun)( kardeş)?$/u.test(t)?"activity":/^(teşekkür ederim|sağ ol|teşekkürler)$/u.test(t)?"thanks":null;
 const responses={greeting:{neutral:"Merhaba! Size nasıl yardımcı olabilirim?",friendly:"Selam! Nasıl yardımcı olayım?",formal:"Merhabalar. Size nasıl yardımcı olabilirim?"},activity:{neutral:"Türkçe ifadeleri analiz ediyorum. Bir cümle yazabilirsiniz.",friendly:"Türkçe ifadeleri inceliyorum! Bir cümle yaz, birlikte bakalım.",formal:"Türkçe dil normalizasyonu yapıyorum. İncelenmesini istediğiniz ifadeyi yazabilirsiniz."},thanks:{neutral:"Rica ederim.",friendly:"Ne demek!",formal:"Rica ederim. Yardımcı olabildiysem memnun oldum."}};
 return kind?responses[kind][tone]:"Bu demo cümlenizi standart Türkçeye dönüştürür. Serbest sohbet cevabı için henüz bir dil modeli bağlı değil.";
}
