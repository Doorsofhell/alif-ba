package io.github.doorsofhell.alifba;

import androidx.activity.ComponentActivity;
import androidx.activity.OnBackPressedCallback;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.speech.RecognizerIntent;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.view.View;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.window.OnBackInvokedDispatcher;
import androidx.webkit.WebViewAssetLoader;
import org.json.JSONObject;
import java.io.ByteArrayInputStream;
import java.util.ArrayList;
import java.util.Locale;

/** Offline-first shell. Only signed, bundled content can access the speech bridge. */
public final class MainActivity extends ComponentActivity {
    private static final String ORIGIN="https://appassets.androidplatform.net";
    private static final String HOME=ORIGIN+"/assets/index.html";
    private static final int SPEECH_REQUEST=41;
    private WebView web;
    private TextToSpeech tts;
    private boolean ttsReady=false,stopped=false;
    private String recognitionId;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
        web=new WebView(this);
        web.setBackgroundColor(Color.rgb(255,246,228));
        FrameLayout root=new FrameLayout(this);root.setBackgroundColor(Color.rgb(255,246,228));
        root.addView(web,new FrameLayout.LayoutParams(-1,-1));setContentView(root);
        root.setOnApplyWindowInsetsListener((v,insets)->{
            if(Build.VERSION.SDK_INT>=30){android.graphics.Insets i=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout());v.setPadding(i.left,i.top,i.right,i.bottom);}
            else v.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());
            return insets;
        });
        WebSettings s=web.getSettings();
        s.setJavaScriptEnabled(true);s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);s.setAllowContentAccess(false);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setSupportMultipleWindows(false);s.setJavaScriptCanOpenWindowsAutomatically(false);
        WebView.setWebContentsDebuggingEnabled(BuildConfig.DEBUG);
        final WebViewAssetLoader loader=new WebViewAssetLoader.Builder().addPathHandler("/assets/",new WebViewAssetLoader.AssetsPathHandler(this)).build();
        web.setWebViewClient(new WebViewClient(){
            @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
                Uri u=r.getUrl();
                if("https".equals(u.getScheme())&&"appassets.androidplatform.net".equals(u.getHost())&&u.getPort()==-1){
                    WebResourceResponse local=loader.shouldInterceptRequest(u);if(local!=null)return local;
                }
                return new WebResourceResponse("text/plain","UTF-8",404,"Not Found",null,new ByteArrayInputStream(new byte[0]));
            }
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){
                Uri u=r.getUrl();
                if("https".equals(u.getScheme())&&"appassets.androidplatform.net".equals(u.getHost())&&u.getPath().startsWith("/assets/"))return false;
                if(r.isForMainFrame()&&r.hasGesture()&&("https".equals(u.getScheme())||"http".equals(u.getScheme())))try{startActivity(new Intent(Intent.ACTION_VIEW,u));}catch(ActivityNotFoundException ignored){}
                return true;
            }
            @Override public void onPageFinished(WebView v,String url){if(ttsReady)event("ready","","");}
        });
        web.setWebChromeClient(new WebChromeClient());
        web.addJavascriptInterface(new SpeechBridge(),"AlifAndroid");
        tts=new TextToSpeech(this,status->{ttsReady=status==TextToSpeech.SUCCESS;if(ttsReady)event("ready","","");});
        tts.setOnUtteranceProgressListener(new UtteranceProgressListener(){
            @Override public void onStart(String id){event("start",id,"");}
            @Override public void onDone(String id){event("end",id,"");}
            @Override public void onError(String id){event("error",id,"synthesis-failed");}
        });
        getOnBackPressedDispatcher().addCallback(this,new OnBackPressedCallback(true){@Override public void handleOnBackPressed(){back();}});
        if(state==null||web.restoreState(state)==null)web.loadUrl(HOME);
    }
    private void event(String type,String id,String value){
        if(web==null||isFinishing())return;
        runOnUiThread(()->web.evaluateJavascript("window.__alifNativeEvent&&window.__alifNativeEvent("+JSONObject.quote(type)+","+JSONObject.quote(id==null?"":id)+","+JSONObject.quote(value==null?"":value)+")",null));
    }
    private void back(){web.evaluateJavascript("window.AlifNativeBack?AlifNativeBack():false",handled->{if(!"true".equals(handled))finish();});}
    @Override protected void onSaveInstanceState(Bundle state){super.onSaveInstanceState(state);web.saveState(state);}
    @Override protected void onPause(){super.onPause();stopped=true;if(tts!=null)tts.stop();web.evaluateJavascript("window.AlifNativePause&&AlifNativePause();document.dispatchEvent(new Event('alifba:native-pause'))",null);web.onPause();}
    @Override protected void onResume(){super.onResume();stopped=false;if(web!=null){web.onResume();web.evaluateJavascript("window.AlifAudio&&AlifAudio.resume()",null);}}
    @Override protected void onDestroy(){if(tts!=null){tts.stop();tts.shutdown();}if(web!=null){web.removeJavascriptInterface("AlifAndroid");web.destroy();web=null;}super.onDestroy();}
    public final class SpeechBridge {
        @JavascriptInterface public void exitApp(){runOnUiThread(()->MainActivity.this.finish());}
        @JavascriptInterface public void speak(String id,String text,String language,float rate,float volume){
            if(id==null||id.length()>80||text==null||text.length()>8000)return;
            runOnUiThread(()->{
                if(!ttsReady||stopped){event("error",id,"synthesis-unavailable");return;}
                Locale locale=language!=null&&language.startsWith("fr")?Locale.FRANCE:Locale.forLanguageTag("ar-SA");
                int result=tts.setLanguage(locale);
                if(result==TextToSpeech.LANG_MISSING_DATA||result==TextToSpeech.LANG_NOT_SUPPORTED){event("error",id,"language-unavailable");return;}
                tts.setSpeechRate(Math.max(.4f,Math.min(1.6f,rate)));
                Bundle args=new Bundle();args.putFloat(TextToSpeech.Engine.KEY_PARAM_VOLUME,Math.max(0,Math.min(1,volume)));
                if(tts.speak(text,TextToSpeech.QUEUE_FLUSH,args,id)==TextToSpeech.ERROR)event("error",id,"synthesis-failed");
            });
        }
        @JavascriptInterface public void cancel(){runOnUiThread(()->{if(tts!=null)tts.stop();});}
        @JavascriptInterface public void recognize(String id){
            if(id==null||id.length()>80)return;
            runOnUiThread(()->{if(stopped)return;recognitionId=id;
                Intent i=new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
                i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
                i.putExtra(RecognizerIntent.EXTRA_LANGUAGE,"fr-FR");i.putExtra(RecognizerIntent.EXTRA_PROMPT,"Aide, répète ou accueil");
                try{startActivityForResult(i,SPEECH_REQUEST);}catch(ActivityNotFoundException e){event("recognition-error",id,"service-not-allowed");recognitionId=null;}
            });
        }
        @JavascriptInterface public void cancelRecognition(){runOnUiThread(()->{if(recognitionId!=null){String id=recognitionId;recognitionId=null;event("recognition-end",id,"");}});}
    }
    @Override protected void onActivityResult(int request,int result,Intent data){
        super.onActivityResult(request,result,data);
        if(request!=SPEECH_REQUEST||recognitionId==null)return;String id=recognitionId;recognitionId=null;
        ArrayList<String> words=data==null?null:data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS);
        if(result==RESULT_OK&&words!=null&&!words.isEmpty())event("recognition-result",id,words.get(0));else event("recognition-error",id,"no-speech");
        event("recognition-end",id,"");
    }
}
