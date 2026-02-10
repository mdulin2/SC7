## Solution 

### View the DOM (1/3)
The contents of the page contains an HTML comment. To view this, we need to use the `developer mode` of the browser. In Chrome and FireFox, `Cmd+Shift+I` opens developer mode but this can be done in the side bar as well. 

Review the DOM elements of the page - this is typically the first tab in developer mode. In FireFox, it's called Inspector. In Chrome it's called `elements`. 

The DOM values are *nested*. To see more of the DOM, you can press them to open it. The flag is under `body->div`. The flag will be prefixed with `SC7`. 

Flag: SC7{IsThisTheRealFlag?798986666}

### Edit the DOM (2/3)
To get into the DOM, please review the first challenge in the series `View the DOM`.

Under `body->div->form->div` there is an input field named `disabledCheckbox`. It has the attribute `disabled=""`; this is what is making the checkbox disabled. 

Remove the attribute from the page by clicking on it and removing the key and the value. The page should automatically save the changes after this. Click submit to get the flag.

Flag: SC7{checkcheckcheckmate}

### Annoying Ad (3/3)
To get into the DOM, please review the first challenge in the series `View the DOM`.

There is a node in the DOM with the id `ad-overlay` underneath the `body`. Right click on this node to get a new menu - this will give you the option `Delete Node`. Click on `Delete Node` to delete the ad.

It should be noted that removing the `ad-container` will make the button *appear* clickable but it's not. The `ad-overlay` is the one that must be deleted.

Click on the button underneath the ad to get the flag.

Flag: SC7{ads_need_to_go!}
